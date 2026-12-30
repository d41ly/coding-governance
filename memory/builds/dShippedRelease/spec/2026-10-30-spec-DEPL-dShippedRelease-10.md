# DEPL-dShippedRelease-10 — the kit factory, its conformance gate, and one version and one wiring verdict

**Status:** CLOSED · rev-11 · 2026-12-28 · node d · Tier-2 · base 04fefcde · streams deployer · order 1 · closes DEPL-dShippedRelease-38 DEPL-dShippedRelease-146 · advances DEPL-dShippedRelease-32

**Carries:** cl-dClosedLoop-0420@7a9716bf whole
**Carries:** node:item.kits.version

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-10-30-build-DEPL-dShippedRelease-1-agent-ledger.md](../build/2026-10-30-build-DEPL-dShippedRelease-1-agent-ledger.md) | log | DEPL-dShippedRelease-1 DEPL-dShippedRelease-2 DEPL-dShippedRelease-3 DEPL-dShippedRelease-4 DEPL-dShippedRelease-5 DEPL-dShippedRelease-6 DEPL-dShippedRelease-7 DEPL-dShippedRelease-8 DEPL-dShippedRelease-9 DEPL-dShippedRelease-11 DEPL-dShippedRelease-12 DEPL-dShippedRelease-13 DEPL-dShippedRelease-14 DEPL-dShippedRelease-15 DEPL-dShippedRelease-16 DEPL-dShippedRelease-17 DEPL-dShippedRelease-18 DEPL-dShippedRelease-19 DEPL-dShippedRelease-20 DEPL-dShippedRelease-21 DEPL-dShippedRelease-22 DEPL-dShippedRelease-23 DEPL-dShippedRelease-24 DEPL-dShippedRelease-25 DEPL-dShippedRelease-26 DEPL-dShippedRelease-27 DEPL-dShippedRelease-28 DEPL-dShippedRelease-29 DEPL-dShippedRelease-30 DEPL-dShippedRelease-31 DEPL-dShippedRelease-49 DEPL-dShippedRelease-50 DEPL-dShippedRelease-51 DEPL-dShippedRelease-52 DEPL-dShippedRelease-53 DEPL-dShippedRelease-54 DEPL-dShippedRelease-55 DEPL-dShippedRelease-56 DEPL-dShippedRelease-57 DEPL-dShippedRelease-58 DEPL-dShippedRelease-59 DEPL-dShippedRelease-60 DEPL-dShippedRelease-61 DEPL-dShippedRelease-62 DEPL-dShippedRelease-63 DEPL-dShippedRelease-64 DEPL-dShippedRelease-65 DEPL-dShippedRelease-66 DEPL-dShippedRelease-67 DEPL-dShippedRelease-68 DEPL-dShippedRelease-69 DEPL-dShippedRelease-70 DEPL-dShippedRelease-71 DEPL-dShippedRelease-72 DEPL-dShippedRelease-73 DEPL-dShippedRelease-74 DEPL-dShippedRelease-75 DEPL-dShippedRelease-76 DEPL-dShippedRelease-77 DEPL-dShippedRelease-78 DEPL-dShippedRelease-79 DEPL-dShippedRelease-80 DEPL-dShippedRelease-81 DEPL-dShippedRelease-82 DEPL-dShippedRelease-83 DEPL-dShippedRelease-84 DEPL-dShippedRelease-85 DEPL-dShippedRelease-86 DEPL-dShippedRelease-87 DEPL-dShippedRelease-88 DEPL-dShippedRelease-89 DEPL-dShippedRelease-90 DEPL-dShippedRelease-91 DEPL-dShippedRelease-92 DEPL-dShippedRelease-93 DEPL-dShippedRelease-94 DEPL-dShippedRelease-95 DEPL-dShippedRelease-96 DEPL-dShippedRelease-97 DEPL-dShippedRelease-98 DEPL-dShippedRelease-99 DEPL-dShippedRelease-100 DEPL-dShippedRelease-101 DEPL-dShippedRelease-102 DEPL-dShippedRelease-103 DEPL-dShippedRelease-104 DEPL-dShippedRelease-105 DEPL-dShippedRelease-106 DEPL-dShippedRelease-108 DEPL-dShippedRelease-109 DEPL-dShippedRelease-110 DEPL-dShippedRelease-111 DEPL-dShippedRelease-112 DEPL-dShippedRelease-113 DEPL-dShippedRelease-114 DEPL-dShippedRelease-115 DEPL-dShippedRelease-116 DEPL-dShippedRelease-117 DEPL-dShippedRelease-118 DEPL-dShippedRelease-119 DEPL-dShippedRelease-120 DEPL-dShippedRelease-121 DEPL-dShippedRelease-122 DEPL-dShippedRelease-123 DEPL-dShippedRelease-124 DEPL-dShippedRelease-125 DEPL-dShippedRelease-126 DEPL-dShippedRelease-127 DEPL-dShippedRelease-128 DEPL-dShippedRelease-129 DEPL-dShippedRelease-130 DEPL-dShippedRelease-131 DEPL-dShippedRelease-132 DEPL-dShippedRelease-133 DEPL-dShippedRelease-134 DEPL-dShippedRelease-135 DEPL-dShippedRelease-136 DEPL-dShippedRelease-137 DEPL-dShippedRelease-138 DEPL-dShippedRelease-140 DEPL-dShippedRelease-141 DEPL-dShippedRelease-142 DEPL-dShippedRelease-143 DEPL-dShippedRelease-144 DEPL-dShippedRelease-145 DEPL-dShippedRelease-178 DEPL-dShippedRelease-179 |
| [2026-10-30-build-DEPL-dShippedRelease-1-spec-stage-returns.md](../build/2026-10-30-build-DEPL-dShippedRelease-1-spec-stage-returns.md) | research | DEPL-dShippedRelease-1 DEPL-dShippedRelease-2 DEPL-dShippedRelease-3 DEPL-dShippedRelease-4 DEPL-dShippedRelease-5 DEPL-dShippedRelease-6 DEPL-dShippedRelease-7 DEPL-dShippedRelease-8 DEPL-dShippedRelease-9 DEPL-dShippedRelease-11 DEPL-dShippedRelease-12 DEPL-dShippedRelease-13 DEPL-dShippedRelease-14 DEPL-dShippedRelease-15 DEPL-dShippedRelease-16 DEPL-dShippedRelease-17 DEPL-dShippedRelease-18 DEPL-dShippedRelease-19 DEPL-dShippedRelease-20 DEPL-dShippedRelease-21 DEPL-dShippedRelease-22 DEPL-dShippedRelease-23 DEPL-dShippedRelease-24 DEPL-dShippedRelease-25 DEPL-dShippedRelease-26 DEPL-dShippedRelease-27 DEPL-dShippedRelease-28 DEPL-dShippedRelease-29 DEPL-dShippedRelease-30 DEPL-dShippedRelease-31 |
| [2026-10-30-build-DEPL-dShippedRelease-9-reuse-scout-e.md](../build/2026-10-30-build-DEPL-dShippedRelease-9-reuse-scout-e.md) | research | DEPL-dShippedRelease-9 DEPL-dShippedRelease-21 DEPL-dShippedRelease-23 DEPL-dShippedRelease-24 |
| [2026-12-26-build-DEPL-dShippedRelease-1-role-metrics.tsv](../build/2026-12-26-build-DEPL-dShippedRelease-1-role-metrics.tsv) | log | DEPL-dShippedRelease-1 DEPL-dShippedRelease-2 DEPL-dShippedRelease-3 DEPL-dShippedRelease-4 DEPL-dShippedRelease-5 DEPL-dShippedRelease-6 DEPL-dShippedRelease-7 DEPL-dShippedRelease-8 DEPL-dShippedRelease-9 DEPL-dShippedRelease-11 DEPL-dShippedRelease-12 DEPL-dShippedRelease-13 DEPL-dShippedRelease-14 DEPL-dShippedRelease-15 DEPL-dShippedRelease-16 DEPL-dShippedRelease-17 DEPL-dShippedRelease-18 DEPL-dShippedRelease-19 DEPL-dShippedRelease-20 DEPL-dShippedRelease-21 DEPL-dShippedRelease-22 DEPL-dShippedRelease-23 DEPL-dShippedRelease-24 DEPL-dShippedRelease-25 DEPL-dShippedRelease-26 DEPL-dShippedRelease-27 DEPL-dShippedRelease-28 DEPL-dShippedRelease-29 DEPL-dShippedRelease-30 DEPL-dShippedRelease-31 DEPL-dShippedRelease-49 DEPL-dShippedRelease-50 DEPL-dShippedRelease-51 DEPL-dShippedRelease-52 DEPL-dShippedRelease-53 DEPL-dShippedRelease-54 DEPL-dShippedRelease-55 DEPL-dShippedRelease-56 DEPL-dShippedRelease-57 DEPL-dShippedRelease-58 DEPL-dShippedRelease-59 DEPL-dShippedRelease-60 DEPL-dShippedRelease-61 DEPL-dShippedRelease-62 DEPL-dShippedRelease-63 DEPL-dShippedRelease-64 DEPL-dShippedRelease-65 DEPL-dShippedRelease-66 DEPL-dShippedRelease-67 DEPL-dShippedRelease-68 DEPL-dShippedRelease-69 DEPL-dShippedRelease-70 DEPL-dShippedRelease-71 DEPL-dShippedRelease-72 DEPL-dShippedRelease-73 DEPL-dShippedRelease-74 DEPL-dShippedRelease-75 DEPL-dShippedRelease-76 DEPL-dShippedRelease-77 DEPL-dShippedRelease-78 DEPL-dShippedRelease-79 DEPL-dShippedRelease-80 DEPL-dShippedRelease-81 DEPL-dShippedRelease-82 DEPL-dShippedRelease-83 DEPL-dShippedRelease-84 DEPL-dShippedRelease-85 DEPL-dShippedRelease-86 DEPL-dShippedRelease-87 DEPL-dShippedRelease-88 DEPL-dShippedRelease-89 DEPL-dShippedRelease-90 DEPL-dShippedRelease-91 DEPL-dShippedRelease-92 DEPL-dShippedRelease-93 DEPL-dShippedRelease-94 DEPL-dShippedRelease-95 DEPL-dShippedRelease-96 DEPL-dShippedRelease-97 DEPL-dShippedRelease-98 DEPL-dShippedRelease-99 DEPL-dShippedRelease-100 DEPL-dShippedRelease-101 DEPL-dShippedRelease-102 DEPL-dShippedRelease-103 DEPL-dShippedRelease-104 DEPL-dShippedRelease-105 DEPL-dShippedRelease-106 DEPL-dShippedRelease-108 DEPL-dShippedRelease-109 DEPL-dShippedRelease-110 DEPL-dShippedRelease-111 DEPL-dShippedRelease-112 DEPL-dShippedRelease-113 DEPL-dShippedRelease-114 DEPL-dShippedRelease-115 DEPL-dShippedRelease-116 DEPL-dShippedRelease-117 DEPL-dShippedRelease-118 DEPL-dShippedRelease-119 DEPL-dShippedRelease-120 DEPL-dShippedRelease-121 DEPL-dShippedRelease-122 DEPL-dShippedRelease-123 DEPL-dShippedRelease-124 DEPL-dShippedRelease-125 DEPL-dShippedRelease-126 DEPL-dShippedRelease-127 DEPL-dShippedRelease-128 DEPL-dShippedRelease-129 DEPL-dShippedRelease-130 DEPL-dShippedRelease-131 DEPL-dShippedRelease-132 DEPL-dShippedRelease-133 DEPL-dShippedRelease-134 DEPL-dShippedRelease-135 DEPL-dShippedRelease-136 DEPL-dShippedRelease-137 DEPL-dShippedRelease-138 DEPL-dShippedRelease-140 DEPL-dShippedRelease-141 DEPL-dShippedRelease-142 DEPL-dShippedRelease-143 DEPL-dShippedRelease-144 DEPL-dShippedRelease-145 DEPL-dShippedRelease-178 DEPL-dShippedRelease-179 |
| [2026-12-26-build-DEPL-dShippedRelease-10-1-acceptance-ledger.md](../build/2026-12-26-build-DEPL-dShippedRelease-10-1-acceptance-ledger.md) | log | — |
| [2026-12-26-build-DEPL-dShippedRelease-10-deviation-782.md](../build/2026-12-26-build-DEPL-dShippedRelease-10-deviation-782.md) | deviation | — |
| [2026-12-26-build-DEPL-dShippedRelease-10-deviation-783.md](../build/2026-12-26-build-DEPL-dShippedRelease-10-deviation-783.md) | deviation | — |
| [2026-12-26-build-DEPL-dShippedRelease-10-deviation-784.md](../build/2026-12-26-build-DEPL-dShippedRelease-10-deviation-784.md) | deviation | — |
| [2026-12-26-build-DEPL-dShippedRelease-10-deviation-785.md](../build/2026-12-26-build-DEPL-dShippedRelease-10-deviation-785.md) | deviation | — |
| [2026-12-26-build-DEPL-dShippedRelease-10-deviation-786.md](../build/2026-12-26-build-DEPL-dShippedRelease-10-deviation-786.md) | deviation | — |
| [2026-12-26-build-DEPL-dShippedRelease-10-deviation-787.md](../build/2026-12-26-build-DEPL-dShippedRelease-10-deviation-787.md) | deviation | — |
| [2026-12-26-build-DEPL-dShippedRelease-10-deviation-788.md](../build/2026-12-26-build-DEPL-dShippedRelease-10-deviation-788.md) | deviation | — |
| [2026-12-26-build-DEPL-dShippedRelease-10-deviation-789.md](../build/2026-12-26-build-DEPL-dShippedRelease-10-deviation-789.md) | deviation | — |
| [2026-12-26-build-DEPL-dShippedRelease-10-deviation-790.md](../build/2026-12-26-build-DEPL-dShippedRelease-10-deviation-790.md) | deviation | — |
| [2026-12-26-build-DEPL-dShippedRelease-10-widen-1.md](../build/2026-12-26-build-DEPL-dShippedRelease-10-widen-1.md) | widen | — |
| [2026-12-26-build-DEPL-dShippedRelease-10-widen-2.md](../build/2026-12-26-build-DEPL-dShippedRelease-10-widen-2.md) | widen | — |
| [2026-12-26-build-DEPL-dShippedRelease-10-widen-3.md](../build/2026-12-26-build-DEPL-dShippedRelease-10-widen-3.md) | widen | — |
| [2026-12-26-build-DEPL-dShippedRelease-10-widen-4.md](../build/2026-12-26-build-DEPL-dShippedRelease-10-widen-4.md) | widen | — |
| [2026-12-26-build-DEPL-dShippedRelease-10-widen-5.md](../build/2026-12-26-build-DEPL-dShippedRelease-10-widen-5.md) | widen | — |
| [2026-12-28-build-DEPL-dShippedRelease-10-deviation-1083.md](../build/2026-12-28-build-DEPL-dShippedRelease-10-deviation-1083.md) | deviation | — |
| [2026-12-30-build-DEPL-dShippedRelease-1-seen-red.md](../build/2026-12-30-build-DEPL-dShippedRelease-1-seen-red.md) | journal | DEPL-dShippedRelease-1 DEPL-dShippedRelease-3 DEPL-dShippedRelease-4 DEPL-dShippedRelease-6 DEPL-dShippedRelease-7 DEPL-dShippedRelease-8 DEPL-dShippedRelease-9 DEPL-dShippedRelease-11 DEPL-dShippedRelease-15 DEPL-dShippedRelease-16 DEPL-dShippedRelease-17 DEPL-dShippedRelease-19 DEPL-dShippedRelease-20 DEPL-dShippedRelease-21 DEPL-dShippedRelease-22 DEPL-dShippedRelease-23 DEPL-dShippedRelease-24 DEPL-dShippedRelease-26 DEPL-dShippedRelease-27 DEPL-dShippedRelease-31 DEPL-dShippedRelease-66 DEPL-dShippedRelease-69 DEPL-dShippedRelease-102 DEPL-dShippedRelease-122 DEPL-dShippedRelease-125 DEPL-dShippedRelease-126 DEPL-dShippedRelease-128 DEPL-dShippedRelease-143 DEPL-dShippedRelease-179 |
| [2026-10-30-prompt-DEPL-dShippedRelease-1-spec-brief.md](../prompts/2026-10-30-prompt-DEPL-dShippedRelease-1-spec-brief.md) | research | DEPL-dShippedRelease-1 DEPL-dShippedRelease-2 DEPL-dShippedRelease-3 DEPL-dShippedRelease-4 DEPL-dShippedRelease-5 DEPL-dShippedRelease-6 DEPL-dShippedRelease-7 DEPL-dShippedRelease-8 DEPL-dShippedRelease-9 DEPL-dShippedRelease-11 DEPL-dShippedRelease-12 DEPL-dShippedRelease-13 DEPL-dShippedRelease-14 DEPL-dShippedRelease-15 DEPL-dShippedRelease-16 DEPL-dShippedRelease-17 DEPL-dShippedRelease-18 DEPL-dShippedRelease-19 DEPL-dShippedRelease-20 DEPL-dShippedRelease-21 DEPL-dShippedRelease-22 DEPL-dShippedRelease-23 DEPL-dShippedRelease-24 DEPL-dShippedRelease-25 DEPL-dShippedRelease-26 DEPL-dShippedRelease-27 DEPL-dShippedRelease-28 DEPL-dShippedRelease-29 DEPL-dShippedRelease-30 DEPL-dShippedRelease-31 |
| [2026-12-26-prompt-DEPL-dShippedRelease-10-1-prompt-writer.md](../prompts/2026-12-26-prompt-DEPL-dShippedRelease-10-1-prompt-writer.md) | log | — |
| [2026-12-26-prompt-DEPL-dShippedRelease-10-2-spec-writer.md](../prompts/2026-12-26-prompt-DEPL-dShippedRelease-10-2-spec-writer.md) | log | — |
| [2026-12-26-prompt-DEPL-dShippedRelease-10-3-prompt-writer.md](../prompts/2026-12-26-prompt-DEPL-dShippedRelease-10-3-prompt-writer.md) | log | — |
| [2026-12-26-prompt-DEPL-dShippedRelease-10-4-spec-writer.md](../prompts/2026-12-26-prompt-DEPL-dShippedRelease-10-4-spec-writer.md) | log | — |
| [2026-12-26-prompt-DEPL-dShippedRelease-10-5-prompt-writer.md](../prompts/2026-12-26-prompt-DEPL-dShippedRelease-10-5-prompt-writer.md) | log | — |
| [2026-12-26-prompt-DEPL-dShippedRelease-10-6-spec-writer.md](../prompts/2026-12-26-prompt-DEPL-dShippedRelease-10-6-spec-writer.md) | log | — |
| [2026-12-26-prompt-DEPL-dShippedRelease-10-7-prompt-writer.md](../prompts/2026-12-26-prompt-DEPL-dShippedRelease-10-7-prompt-writer.md) | log | — |
| [2026-12-26-prompt-DEPL-dShippedRelease-10-8-spec-writer.md](../prompts/2026-12-26-prompt-DEPL-dShippedRelease-10-8-spec-writer.md) | log | — |
| [2026-12-26-prompt-DEPL-dShippedRelease-10-build-brief.md](../prompts/2026-12-26-prompt-DEPL-dShippedRelease-10-build-brief.md) | research | — |
| [2026-12-26-prompt-DEPL-dShippedRelease-10-fix-brief-2.md](../prompts/2026-12-26-prompt-DEPL-dShippedRelease-10-fix-brief-2.md) | research | — |
| [2026-12-26-prompt-DEPL-dShippedRelease-10-fix-brief.md](../prompts/2026-12-26-prompt-DEPL-dShippedRelease-10-fix-brief.md) | research | — |
| [2026-12-26-prompt-DEPL-dShippedRelease-10-fold-2.md](../prompts/2026-12-26-prompt-DEPL-dShippedRelease-10-fold-2.md) | research | — |
| [2026-12-26-prompt-DEPL-dShippedRelease-10-fold.md](../prompts/2026-12-26-prompt-DEPL-dShippedRelease-10-fold.md) | research | — |
| [2026-12-28-prompt-DEPL-dShippedRelease-10-1-prompt-writer.md](../prompts/2026-12-28-prompt-DEPL-dShippedRelease-10-1-prompt-writer.md) | log | — |
| [2026-12-28-prompt-DEPL-dShippedRelease-10-2-spec-writer.md](../prompts/2026-12-28-prompt-DEPL-dShippedRelease-10-2-spec-writer.md) | log | — |
| [2026-12-28-prompt-DEPL-dShippedRelease-10-fold.md](../prompts/2026-12-28-prompt-DEPL-dShippedRelease-10-fold.md) | research | — |
| [2026-10-30-review-DEPL-dShippedRelease-1-spec-audit-round1.md](../reviews/2026-10-30-review-DEPL-dShippedRelease-1-spec-audit-round1.md) | spec-audit | DEPL-dShippedRelease-21 DEPL-dShippedRelease-23 DEPL-dShippedRelease-31 DEPL-dShippedRelease-11 DEPL-dShippedRelease-12 DEPL-dShippedRelease-1 DEPL-dShippedRelease-2 DEPL-dShippedRelease-13 DEPL-dShippedRelease-4 DEPL-dShippedRelease-14 DEPL-dShippedRelease-15 DEPL-dShippedRelease-6 DEPL-dShippedRelease-27 DEPL-dShippedRelease-5 DEPL-dShippedRelease-30 DEPL-dShippedRelease-3 DEPL-dShippedRelease-25 DEPL-dShippedRelease-7 DEPL-dShippedRelease-16 DEPL-dShippedRelease-20 DEPL-dShippedRelease-17 DEPL-dShippedRelease-28 DEPL-dShippedRelease-29 DEPL-dShippedRelease-18 DEPL-dShippedRelease-24 DEPL-dShippedRelease-8 DEPL-dShippedRelease-26 DEPL-dShippedRelease-19 DEPL-dShippedRelease-22 DEPL-dShippedRelease-9 |
| [2026-12-30-review-DEPL-dShippedRelease-1-closing-diff-review-area-a-round1.md](../reviews/2026-12-30-review-DEPL-dShippedRelease-1-closing-diff-review-area-a-round1.md) | diff-review | DEPL-dShippedRelease-1 DEPL-dShippedRelease-2 DEPL-dShippedRelease-3 DEPL-dShippedRelease-4 DEPL-dShippedRelease-5 DEPL-dShippedRelease-6 DEPL-dShippedRelease-7 DEPL-dShippedRelease-8 DEPL-dShippedRelease-9 DEPL-dShippedRelease-11 DEPL-dShippedRelease-12 DEPL-dShippedRelease-13 DEPL-dShippedRelease-14 DEPL-dShippedRelease-15 DEPL-dShippedRelease-16 DEPL-dShippedRelease-17 DEPL-dShippedRelease-18 DEPL-dShippedRelease-19 DEPL-dShippedRelease-20 DEPL-dShippedRelease-21 DEPL-dShippedRelease-22 DEPL-dShippedRelease-23 DEPL-dShippedRelease-24 DEPL-dShippedRelease-25 DEPL-dShippedRelease-26 DEPL-dShippedRelease-27 DEPL-dShippedRelease-28 DEPL-dShippedRelease-29 DEPL-dShippedRelease-30 DEPL-dShippedRelease-31 DEPL-dShippedRelease-49 DEPL-dShippedRelease-50 DEPL-dShippedRelease-51 DEPL-dShippedRelease-52 DEPL-dShippedRelease-53 DEPL-dShippedRelease-54 DEPL-dShippedRelease-55 DEPL-dShippedRelease-56 DEPL-dShippedRelease-57 DEPL-dShippedRelease-58 DEPL-dShippedRelease-59 DEPL-dShippedRelease-60 DEPL-dShippedRelease-61 DEPL-dShippedRelease-62 DEPL-dShippedRelease-63 DEPL-dShippedRelease-64 DEPL-dShippedRelease-65 DEPL-dShippedRelease-66 DEPL-dShippedRelease-67 DEPL-dShippedRelease-68 DEPL-dShippedRelease-69 DEPL-dShippedRelease-70 DEPL-dShippedRelease-71 DEPL-dShippedRelease-72 DEPL-dShippedRelease-73 DEPL-dShippedRelease-74 DEPL-dShippedRelease-75 DEPL-dShippedRelease-76 DEPL-dShippedRelease-77 DEPL-dShippedRelease-78 DEPL-dShippedRelease-79 DEPL-dShippedRelease-80 DEPL-dShippedRelease-81 DEPL-dShippedRelease-82 DEPL-dShippedRelease-83 DEPL-dShippedRelease-84 DEPL-dShippedRelease-85 DEPL-dShippedRelease-86 DEPL-dShippedRelease-87 DEPL-dShippedRelease-88 DEPL-dShippedRelease-89 DEPL-dShippedRelease-90 DEPL-dShippedRelease-91 DEPL-dShippedRelease-92 DEPL-dShippedRelease-93 DEPL-dShippedRelease-94 DEPL-dShippedRelease-95 DEPL-dShippedRelease-96 DEPL-dShippedRelease-97 DEPL-dShippedRelease-98 DEPL-dShippedRelease-99 DEPL-dShippedRelease-100 DEPL-dShippedRelease-101 DEPL-dShippedRelease-102 DEPL-dShippedRelease-103 DEPL-dShippedRelease-104 DEPL-dShippedRelease-105 DEPL-dShippedRelease-106 DEPL-dShippedRelease-108 DEPL-dShippedRelease-109 DEPL-dShippedRelease-110 DEPL-dShippedRelease-111 DEPL-dShippedRelease-112 DEPL-dShippedRelease-113 DEPL-dShippedRelease-114 DEPL-dShippedRelease-115 DEPL-dShippedRelease-116 DEPL-dShippedRelease-117 DEPL-dShippedRelease-118 DEPL-dShippedRelease-119 DEPL-dShippedRelease-120 DEPL-dShippedRelease-121 DEPL-dShippedRelease-122 DEPL-dShippedRelease-123 DEPL-dShippedRelease-124 DEPL-dShippedRelease-125 DEPL-dShippedRelease-126 DEPL-dShippedRelease-127 DEPL-dShippedRelease-128 DEPL-dShippedRelease-129 DEPL-dShippedRelease-130 DEPL-dShippedRelease-131 DEPL-dShippedRelease-132 DEPL-dShippedRelease-133 DEPL-dShippedRelease-134 DEPL-dShippedRelease-135 DEPL-dShippedRelease-136 DEPL-dShippedRelease-137 DEPL-dShippedRelease-138 DEPL-dShippedRelease-140 DEPL-dShippedRelease-141 DEPL-dShippedRelease-142 DEPL-dShippedRelease-143 DEPL-dShippedRelease-144 DEPL-dShippedRelease-145 |
| [2026-12-30-review-DEPL-dShippedRelease-1-closing-diff-review-area-b-round1.md](../reviews/2026-12-30-review-DEPL-dShippedRelease-1-closing-diff-review-area-b-round1.md) | diff-review | DEPL-dShippedRelease-1 DEPL-dShippedRelease-2 DEPL-dShippedRelease-3 DEPL-dShippedRelease-4 DEPL-dShippedRelease-5 DEPL-dShippedRelease-6 DEPL-dShippedRelease-7 DEPL-dShippedRelease-8 DEPL-dShippedRelease-9 DEPL-dShippedRelease-11 DEPL-dShippedRelease-12 DEPL-dShippedRelease-13 DEPL-dShippedRelease-14 DEPL-dShippedRelease-15 DEPL-dShippedRelease-16 DEPL-dShippedRelease-17 DEPL-dShippedRelease-18 DEPL-dShippedRelease-19 DEPL-dShippedRelease-20 DEPL-dShippedRelease-21 DEPL-dShippedRelease-22 DEPL-dShippedRelease-23 DEPL-dShippedRelease-24 DEPL-dShippedRelease-25 DEPL-dShippedRelease-26 DEPL-dShippedRelease-27 DEPL-dShippedRelease-28 DEPL-dShippedRelease-29 DEPL-dShippedRelease-30 DEPL-dShippedRelease-31 DEPL-dShippedRelease-49 DEPL-dShippedRelease-50 DEPL-dShippedRelease-51 DEPL-dShippedRelease-52 DEPL-dShippedRelease-53 DEPL-dShippedRelease-54 DEPL-dShippedRelease-55 DEPL-dShippedRelease-56 DEPL-dShippedRelease-57 DEPL-dShippedRelease-58 DEPL-dShippedRelease-59 DEPL-dShippedRelease-60 DEPL-dShippedRelease-61 DEPL-dShippedRelease-62 DEPL-dShippedRelease-63 DEPL-dShippedRelease-64 DEPL-dShippedRelease-65 DEPL-dShippedRelease-66 DEPL-dShippedRelease-67 DEPL-dShippedRelease-68 DEPL-dShippedRelease-69 DEPL-dShippedRelease-70 DEPL-dShippedRelease-71 DEPL-dShippedRelease-72 DEPL-dShippedRelease-73 DEPL-dShippedRelease-74 DEPL-dShippedRelease-75 DEPL-dShippedRelease-76 DEPL-dShippedRelease-77 DEPL-dShippedRelease-78 DEPL-dShippedRelease-79 DEPL-dShippedRelease-80 DEPL-dShippedRelease-81 DEPL-dShippedRelease-82 DEPL-dShippedRelease-83 DEPL-dShippedRelease-84 DEPL-dShippedRelease-85 DEPL-dShippedRelease-86 DEPL-dShippedRelease-87 DEPL-dShippedRelease-88 DEPL-dShippedRelease-89 DEPL-dShippedRelease-90 DEPL-dShippedRelease-91 DEPL-dShippedRelease-92 DEPL-dShippedRelease-93 DEPL-dShippedRelease-94 DEPL-dShippedRelease-95 DEPL-dShippedRelease-96 DEPL-dShippedRelease-97 DEPL-dShippedRelease-98 DEPL-dShippedRelease-99 DEPL-dShippedRelease-100 DEPL-dShippedRelease-101 DEPL-dShippedRelease-102 DEPL-dShippedRelease-103 DEPL-dShippedRelease-104 DEPL-dShippedRelease-105 DEPL-dShippedRelease-106 DEPL-dShippedRelease-108 DEPL-dShippedRelease-109 DEPL-dShippedRelease-110 DEPL-dShippedRelease-111 DEPL-dShippedRelease-112 DEPL-dShippedRelease-113 DEPL-dShippedRelease-114 DEPL-dShippedRelease-115 DEPL-dShippedRelease-116 DEPL-dShippedRelease-117 DEPL-dShippedRelease-118 DEPL-dShippedRelease-119 DEPL-dShippedRelease-120 DEPL-dShippedRelease-121 DEPL-dShippedRelease-122 DEPL-dShippedRelease-123 DEPL-dShippedRelease-124 DEPL-dShippedRelease-125 DEPL-dShippedRelease-126 DEPL-dShippedRelease-127 DEPL-dShippedRelease-128 DEPL-dShippedRelease-129 DEPL-dShippedRelease-130 DEPL-dShippedRelease-131 DEPL-dShippedRelease-132 DEPL-dShippedRelease-133 DEPL-dShippedRelease-134 DEPL-dShippedRelease-135 DEPL-dShippedRelease-136 DEPL-dShippedRelease-137 DEPL-dShippedRelease-138 DEPL-dShippedRelease-140 DEPL-dShippedRelease-141 DEPL-dShippedRelease-142 DEPL-dShippedRelease-143 DEPL-dShippedRelease-144 DEPL-dShippedRelease-145 |
| [2026-12-30-review-DEPL-dShippedRelease-1-closing-diff-review-area-c-round1.md](../reviews/2026-12-30-review-DEPL-dShippedRelease-1-closing-diff-review-area-c-round1.md) | diff-review | DEPL-dShippedRelease-1 DEPL-dShippedRelease-2 DEPL-dShippedRelease-3 DEPL-dShippedRelease-4 DEPL-dShippedRelease-5 DEPL-dShippedRelease-6 DEPL-dShippedRelease-7 DEPL-dShippedRelease-8 DEPL-dShippedRelease-9 DEPL-dShippedRelease-11 DEPL-dShippedRelease-12 DEPL-dShippedRelease-13 DEPL-dShippedRelease-14 DEPL-dShippedRelease-15 DEPL-dShippedRelease-16 DEPL-dShippedRelease-17 DEPL-dShippedRelease-18 DEPL-dShippedRelease-19 DEPL-dShippedRelease-20 DEPL-dShippedRelease-21 DEPL-dShippedRelease-22 DEPL-dShippedRelease-23 DEPL-dShippedRelease-24 DEPL-dShippedRelease-25 DEPL-dShippedRelease-26 DEPL-dShippedRelease-27 DEPL-dShippedRelease-28 DEPL-dShippedRelease-29 DEPL-dShippedRelease-30 DEPL-dShippedRelease-31 DEPL-dShippedRelease-49 DEPL-dShippedRelease-50 DEPL-dShippedRelease-51 DEPL-dShippedRelease-52 DEPL-dShippedRelease-53 DEPL-dShippedRelease-54 DEPL-dShippedRelease-55 DEPL-dShippedRelease-56 DEPL-dShippedRelease-57 DEPL-dShippedRelease-58 DEPL-dShippedRelease-59 DEPL-dShippedRelease-60 DEPL-dShippedRelease-61 DEPL-dShippedRelease-62 DEPL-dShippedRelease-63 DEPL-dShippedRelease-64 DEPL-dShippedRelease-65 DEPL-dShippedRelease-66 DEPL-dShippedRelease-67 DEPL-dShippedRelease-68 DEPL-dShippedRelease-69 DEPL-dShippedRelease-70 DEPL-dShippedRelease-71 DEPL-dShippedRelease-72 DEPL-dShippedRelease-73 DEPL-dShippedRelease-74 DEPL-dShippedRelease-75 DEPL-dShippedRelease-76 DEPL-dShippedRelease-77 DEPL-dShippedRelease-78 DEPL-dShippedRelease-79 DEPL-dShippedRelease-80 DEPL-dShippedRelease-81 DEPL-dShippedRelease-82 DEPL-dShippedRelease-83 DEPL-dShippedRelease-84 DEPL-dShippedRelease-85 DEPL-dShippedRelease-86 DEPL-dShippedRelease-87 DEPL-dShippedRelease-88 DEPL-dShippedRelease-89 DEPL-dShippedRelease-90 DEPL-dShippedRelease-91 DEPL-dShippedRelease-92 DEPL-dShippedRelease-93 DEPL-dShippedRelease-94 DEPL-dShippedRelease-95 DEPL-dShippedRelease-96 DEPL-dShippedRelease-97 DEPL-dShippedRelease-98 DEPL-dShippedRelease-99 DEPL-dShippedRelease-100 DEPL-dShippedRelease-101 DEPL-dShippedRelease-102 DEPL-dShippedRelease-103 DEPL-dShippedRelease-104 DEPL-dShippedRelease-105 DEPL-dShippedRelease-106 DEPL-dShippedRelease-108 DEPL-dShippedRelease-109 DEPL-dShippedRelease-110 DEPL-dShippedRelease-111 DEPL-dShippedRelease-112 DEPL-dShippedRelease-113 DEPL-dShippedRelease-114 DEPL-dShippedRelease-115 DEPL-dShippedRelease-116 DEPL-dShippedRelease-117 DEPL-dShippedRelease-118 DEPL-dShippedRelease-119 DEPL-dShippedRelease-120 DEPL-dShippedRelease-121 DEPL-dShippedRelease-122 DEPL-dShippedRelease-123 DEPL-dShippedRelease-124 DEPL-dShippedRelease-125 DEPL-dShippedRelease-126 DEPL-dShippedRelease-127 DEPL-dShippedRelease-128 DEPL-dShippedRelease-129 DEPL-dShippedRelease-130 DEPL-dShippedRelease-131 DEPL-dShippedRelease-132 DEPL-dShippedRelease-133 DEPL-dShippedRelease-134 DEPL-dShippedRelease-135 DEPL-dShippedRelease-136 DEPL-dShippedRelease-137 DEPL-dShippedRelease-138 DEPL-dShippedRelease-140 DEPL-dShippedRelease-141 DEPL-dShippedRelease-142 DEPL-dShippedRelease-143 DEPL-dShippedRelease-144 DEPL-dShippedRelease-145 |

<!-- /gen:spec-records -->

## 1. Goal

Kit is, beside lens, the one kind of `tools/playbook/kinds.toml` whose `factory` and `gate` are blank:
31 descriptors carry 36 top-level keys (PINNED at `04fefcde5c`), the one key check,
`tools/govkit/govkit.py#check_descriptor_keys`, never leaves gov (`gap-tool-07`), and wiring and version
lockstep are each judged several ways (`gap-tool-02`). This unit lands the kit schema, the `new tool-kit`
factory, the core `kit conformance` gate over the whole population, the one version check, the one
wiring verdict, and `item.kits.version`, the row and slot for what `cmd_mint` already does.

## 2. Scope (IN)

- **S1** — The schema, `tools/playbook/kit-schema.toml` (I3): a `[kind]` table with `name = "tool-kit"`,
  the kind's own name, which the reader compares, and one `[[field]]` row per top-level descriptor key,
  in PLAY-dOrderedCharter-36 S1's grammar, adding `type` (`text`, `list`, `table`, `rows` or `bool`, or a
  list of those words) and `required` (`every` or `optional`). `toolchain` alone declares a list,
  `["list", "table"]`, since the runtime kit declares its floor as a table and every other kit that
  carries the key declares a list. The schema holds every key a descriptor carries at the pass and the
  keys of S2, read through `read_schema_file`, the file half of `tools/playbook/overlay_rows.py#read_kind_schema`
  factored out (§8 F10). No row declares `widens`, so every field reads fixed, and the `kind.tool-kit` row
  carries no `schema` key, so an overlay table naming a kit stays refused by
  `tools/playbook/overlay_rows.py#read_overlay_rows`. The second list of the same keys,
  `tools/govkit/govkit.py#DESCRIPTOR_KEYS`, is joined to this one (§8 F11). Observed by AC1.
- **S2** — The P28 fields (§8 F3). Two new list keys, `records` (each a `name` of
  `tools/memory-tree/record-kinds.toml`) and `policies` (each a `name` of
  `tools/policy/catalogue.toml`), filled on every descriptor at the pass from the record registry's
  `writer` key and the literal reader census. `layer` and `optional` stay PLAY-dOrderedCharter-16
  S2's; `declares` and `uses` stay on `tools/playbook/layers.toml`'s rows; `units` stays on
  PLAY-dOrderedCharter-9's `instructions.toml`. A third key, `resolves`, lists by entry id, as
  `requires` does, the sibling kits a kit probes and degrades without (§8 F8), and a fourth, `dates`,
  lists paths outside the kit's claim whose moves its version dates (§8 F5). `dates` replaces `version_from.delegates`, which
  `tools/govkit/govkit.py#read_delegates` reads out of the script S9 deletes: memory-tree's row becomes
  `dates = ["{prefix}/check-spec-tokens.py"]`, and that function reads `dates`. Each new key, and the
  `gov` key of `[check]` (S10), gains its `DESCRIPTOR_KEYS` row naming the file that reads it, since
  selfcheck arm 3e refuses an undeclared key. Observed by AC2 and AC5.
  **Readers:** by name: `tools/govkit/govkit.py`, `tools/memory-tree/kit.toml`, `tools/govkit/registry.toml`
  and `tools/govkit/selftest.py` spell `delegates` · by value: `derive_epoch_state`, whose measured paths
  the listed file joins, unchanged.
- **S3** — The gate. `python tools/playbook/kit_factory.py --conform`, leg `kit conformance`, grades
  every descriptor `check_layers.read_descriptors` returns (PLAY-dOrderedCharter-16 §4), by the arms
  of §4 "The arms", each a red naming the descriptor and key. The `requires` and `resolves` arms read
  literal `resolve_kit_dir` calls alone, through `tools/playbook/check_layers.py#derive_resolver_edges`; a
  path literal is no edge there, and an inline copy of a shared primitive is not read. The gate runs
  where govkit is absent, as TOOL-dWitnessedBar-45 S3 requires of a shipped verb, and a registry a tree does not hold prints one
  `not graded here` line naming the arm. An empty population refuses. The leg is a `[[gate_leg]]`
  row of `tools/playbook/kit.toml` in the grammar of `tools/run-gates/leg_factory.py#KEY_ORDER`, carrying
  `enforces` with every tag of the kind's `binds`.
  Observed by AC1, AC2, AC3 and AC5.
- **S4** — The factory. `python tools/playbook/core.py new tool-kit <name> --layer <tag>`, which runs the
  kind row's `factory`, writes `tools/<name>/kit.toml`, a `README.md` carrying the `gov:kit` marker, a
  module holding the version constant, and the `[[entry]]` row of `tools/govkit/registry.toml`. It
  refuses a name that fails `seg` or is taken, and refuses what `--conform` would refuse. In a tree
  holding no deployer registry it writes the three files and says no row was written.
  Observed by AC4.
- **S5** — The kind row. The `kind.tool-kit` row of `tools/playbook/kinds.toml` gains
  `factory` and `gate`, its `population` widens from `{prefix}/*/kit.toml` to `{prefix}/*kit.toml`, the
  pathspec `kind.command` uses, so it holds the flat entries too, and its `kind` row leaves
  `tools/playbook/core-pending.txt`. So does each `leg` row there naming a leg S9 or S10 ends. That list
  only shrinks, so each new leg declares `enforces`: `principle.p16` on the gate, `practice.one-fact` on
  S8's and `practice.derive` on S10's. Observed by AC6.
- **S6** — The readers. `read_kit_rows(root, ids=None)` returns the descriptor rows in install order,
  through `tools/lib/needs_graph.py#derive_needs_order` over each row's `requires`, whose
  `needs_graph_py` inline block `tools/playbook/kit_factory.py` carries, as `tools/loop/loop_lib.py`
  does, the parity arm finding a copy by its marker, so a core reader reaches the order with no govkit.
  `read_python_floor(root)` returns the `<major>.<minor>` text of the one declaration
  `tools/lib/python-floor.txt`, joined from the pair `tools/lib/python_floor.py#read_floor` answers,
  refusing where the file, or `tools/lib`, is absent or malformed. Observed by AC7 and AC8.
- **S7** — The `none` rule (§8 F4). `version_from = { none = … }` is refused unless the kit ships no
  bytes, as the `playbook` entry does since PLAY-dOrderedCharter-31. Each of the seven entries of §4 "The
  version constants" gains a constant, its `gov:kit <id>@1.0` marker on the same line, without which arm
  5c refuses an entry declaring a constant, and a `version_from` row. Observed by AC3 and AC9.
- **S8** — The one version check, `python tools/govkit/govkit.py version [--base <rev>]`, leg
  `kit version (one check)`, an `[[exempt_leg]]` row because versions are minted in gov alone.
  `cmd_version` replaces `cmd_epoch` and calls `derive_version_findings`: well-formedness of each entry's value
  (arm 5's rule), every marker against its constant (arm 5c's), the epoch state
  (`tools/govkit/govkit.py#derive_epoch_state`), each `dates` path, and the template marker's
  presence and form (`tools/check-placeholders.sh`'s default mode). `epoch`'s boundary rule stays: with
  neither `--base` nor `GATE_PUSH_BASE`, a move no bump dates prints `owed at the lander` and passes.
  Observed by AC9 and AC10.
  **Readers:** by name: `tools/govkit/govkit.py` (`cmd_epoch`, its dispatch in `main`, `USAGE`, the comments),
  `upgrade_steps.py`, `step_gate.py`, `adopters.toml`, `registry.toml`, `subject-pins.tsv` and
  `selftest.py` beside it, `run-gates.sh`, its README and its two evidence files,
  `skills/session-kickoff/manifest-check.sh`, `memory/guides/SESSION-KICKOFF.md`,
  `WIRE-INTO-PROJECT.md`, `help/step-gate.md`, `memory/project/docs-undocumented.txt` · by value: the
  `epoch:` lines of `tools/govkit/selftest.py`, rewritten; `mint`, which keeps its verb and its
  `derive_epoch_state` call; the step gate's `verb` class, so `verb:govkit.py:epoch` vanishes and S9's
  row names it.
- **S9** — The four folded checks go. Leg `kit version markers`, the `check-kit-versions` entry (a
  `[[retired]]` row of `tools/govkit/registry.toml`, successor `none`) and
  `tools/check-kit-versions.sh`; leg `verdict epoch (kit version dates the engine)`, its self-test leg,
  and `tools/memory-tree/check-verdict-epoch.sh` with its suite; leg
  `kit epoch (shipped bytes move, the version moves)`; leg `playbook placeholder catalogue` and that
  script's default mode, whose `--check` survival mode stays, read by its own suite alone since the
  `playbook-placeholders` hole left; selfcheck arms 5, 5b and 5c. The step gate reds a member that
  vanishes with no row, so the `[[retired]]` row's `surfaces` names each: the `entry:` member, the
  `file:` and `installable:` members of both deleted scripts and of
  `{prefix}/playbook/check-kit-versions.kit.toml`, and S8's `verb:` member. Observed by AC9 and AC11.
  **Readers:** by name: each re-found by a git grep at the pass, `.governance/deploy.toml`,
  `.memory-tree.conf` (`ARMS_FLOORS`), `WIRE-INTO-PROJECT.md`, `tools/check-testsuite-counts.sh`,
  `tools/drift-audit/README.md`, `tools/drift-audit/drift_report.py`, both `tools/govkit/entries/`
  descriptors, `govkit.py`, `refusal_join.py`, `registry.toml`, `upgrade_steps.py`, `subject-pins.tsv`
  and `fixtures/release-0/arms.toml` under `tools/govkit/`, the README, `kit.toml`, `marker-words.toml`,
  `hygiene-parity.test.sh` and `row_grammar.py` of memory-tree, the `kit.toml` of playbook, policy and
  process-monitor, `tools/playbook/core-pending.txt`, the README, the two evidence files and
  `selftest-budgets.txt` of run-gates, the three `tools/unattended/` checks restating the kit's version,
  `tools/workflows/README.md`, the ledger rows of `memory/project/` keyed by either script, and the
  memory-tree-hygiene, govkit and lexicon dossiers · by value: `tools/govkit/selftest.py`, whose arms
  apply `check-kit-versions` to a target, read `DELEGATES` and drop `check-verdict-epoch.test.sh` from a
  copy, each re-keyed to a surviving entry; the `--closure` verb of `tools/memory-tree/import_walk.py`
  and `derive_import_closure` behind it, whose one caller leaves, while `scan_imports` and
  `derive_module_closure` stay for their readers;
  arm 5b's comparison in `tools/govkit/govkit.py`, which compared gate rows with the registry and has
  no gate left to compare.
- **S10** — The one wiring verdict (§8 F6). `tools/run-gates/kit_wiring.py`, leg
  `kit wiring (every descriptor's check)`, a `[[gate_leg]]` row of `tools/run-gates/kit.toml`, reads every tracked
  descriptor through `regen.read_descriptors`, resolves each `[check]` argv through
  `regen.resolve_argv`, runs every row carrying one and prints one line per kit, red when any row exits
  non-zero. A `[check.gov]` table replaces a row's argv where the tree holds govkit, as
  `tools/run-gates/regen.py#check_when` reads an `exists:` test. `playbook-render` carries the one such
  table, the entry-files compare with `--aliases claude` (§8 F12). The verb takes a `--kits` list of ids,
  and the leg declares `precommit`, `kit_wiring.py --kits unattended`, and the stage `step.build` beside `step.test`,
  both of which the retired `unattended skill wiring` row carried, so a stale render of that Skill still reds at
  the commit. After an install, `tools/govkit/govkit.py#exempt_leg` reads this leg as red for each selected
  kit whose own check fails, and excuses it only where every one of them holds an open gate hole or had
  its configure skipped. Observed by AC12.
  **Readers:** by name: the eleven legs `agent-instructions wiring`, `memory-recall skill wiring`,
  `drift-audit wiring`, `process-monitor wiring`, `runlog skill wiring`, `cleanup skill wiring`,
  `unattended skill wiring`, `run-gates wiring`, `lexicon wiring`, `playbook render wiring` and
  `roles render wiring` retire from `tools/gate-legs.json`, `tools/govkit/subject-pins.tsv`,
  `tools/run-gates/ceiling-evidence.txt`, the
  ten kits' `kit.toml`, the `[[exempt_leg]]` row of `tools/govkit/registry.toml` that holds
  `agent-instructions wiring`, and `tools/playbook/instructions.toml`'s `enforced-by`, with their prose
  in `WIRE-INTO-PROJECT.md`, `help/adopt.md`, `help/roles.md`, `help/upgrade-steps.md`, the
  branch-reconcile, lexicon, roles and runlog READMEs, `tools/lexicon/adopt-lexicon.sh`,
  `tools/lexicon/selftest.py`, `tools/process-monitor/adopt-process-monitor.sh`,
  `tools/roles/adopt-roles.test.sh`, `tools/check-wiring.sh` and the dossiers a git grep of the leg
  names finds · by value: `tools/govkit/matrix.py#SCRATCH_EXPECT`, which keys an expected line by leg name and re-keys to the new
  leg, `tools/govkit/selftest.py#check_descriptor_catalog_arms`, which plants `reads` on the
  `drift-audit wiring` row and moves to another leg, and `tools/govkit/govkit.py#exempt_leg`, which excused
  a red leg by the holes of the kit that owns it and now asks each failing kit on this leg.
- **S11** — `item.kits.version` (§8 F9). One `[[item]]` row in `tools/loop/loop.toml`, §4 "The item",
  `actor = "command:kits.version"`. The point half is landed: `layer.distribution` already lists
  `point.flow.version` in `uses`. `tools/push-main.sh#run_minter` is the slot, unchanged but for one
  phrase: its two announced skips name the version check rather than the push bar's epoch legs, which S9
  ends. The `fallback` of `tools/govkit/entries/push-main.kit.toml` and the lines
  `tools/push-main.test.sh` pins move with it. Observed by AC13.
- **S12** — The docs. A section "The kit factory" in `tools/playbook/README.md`, and a page
  `help/kits.md` with its row in `help/README.md`, stating what `new tool-kit` writes and which legs an
  adopter loses at update. NOT OBSERVED as behaviour: prose.
- **S13** — The `kits` program segment (DEPL-dShippedRelease-7 §8 F6's ask, withdrawn), extending
  `tools/loop/loop_lib.py#PROGRAM_SEGMENTS` and `#check_program`. `kits` joins `PROGRAM_SEGMENTS` with
  one rule of its own: an `item.kits.<name>` row names `step = "none"`, then it is the `kits`
  program's, returned under `kits`, or a gov step, then it is that step's, so S11's `item.kits.version`
  stays in `step.test` beside the step-less rows of DEPL-dShippedRelease-3 and -7. The route target
  `end` is `tools/loop/loop_lib.py#ROUTE_END`, which `#END_ROWS` admits on an `item.adopt.*` row alone;
  `#check_program` admits it on a step-less `item.kits.*` row too, and refuses it on a `kits` row at a
  gov step as on any step row. A step-`kits` row is returned under its step alone, never under `kits`
  as well, so `tools/loop/termination.py#check_reachable` reads each item in one program. Two plants join `PLANTS` and `PLANT_OWED`: `kits-no-step`, an
  `item.kits.*` row naming no step, and `end-on-kits-step`, a `kits` row at a gov step routing to
  `end`. The build run closes ask row DEPL-dShippedRelease-38 when this unit lands. Observed by AC14.

## 3. Non-goals (OUT)

- `purpose`, `installable`, `why_not_installable`, the `[[inline]]` rows and the `kit.toml` for
  govkit and lib: DEPL-dShippedRelease-21, which adds its rows to this schema.
- The runbook: DEPL-dShippedRelease-9 reads `read_kit_rows`.
- The `integrations` kit: DEPL-dShippedRelease-15 creates it with this factory.
- The rendered-destination check. `tools/runtime/harness.py#check_install_targets` already
  grades a literal `.claude/` in a descriptor; this gate does not repeat it.
- `check-wiring.sh`'s session and class arms and its hook-pack arms: TOOL-dWellOiledMachine-10 built
  on that script, which stays.
- Moving `layer`, `declares`, `uses` or `units` onto a new home.
- A reverse join of `records` and `policies`: S3 grades that each name resolves, and does not grade
  that a kit lists every key it reads.

### Edges

- **hands-off** `DEPL-dShippedRelease-21` — `kit-schema.toml`, to which that unit adds `purpose`, `installable` and `[[inline]]`
- **hands-off** `DEPL-dShippedRelease-9` — `kit-schema.toml` and `read_kit_rows`, the fields and the order its runbook renders
- **hands-off** `DEPL-dShippedRelease-26` — `kit-schema.toml` and `read_python_floor`, the floor the factory reads for the platform matrix
- **hands-off** `DEPL-dShippedRelease-17` — `read_kit_rows`, the order a fresh install's walk is compared with (review id 45)
- **hands-off** `DEPL-dShippedRelease-25` — `read_python_floor`, the value the receipt records
- **hands-off** `DEPL-dShippedRelease-3` — S13's `kits` program segment, which holds `item.kits.cut` and `item.kits.notes-review`
- **hands-off** `DEPL-dShippedRelease-7` — S13's `kits` program segment, which holds `item.kits.currency` and `item.kits.adopters` at `step = "none"` and admits their route target `end`
- **consumes-from** external — TOOL-dLinkedLibrary-8's `tools/loop/loop_lib.py#ROUTE_END`, landed, the route target `end` S13 admits on a step-less `item.kits.*` row
- **consumes-from** external — PLAY-dOrderedCharter-7 (`kinds.toml`, `core.py new`, `core-pending.txt`), PLAY-dOrderedCharter-16 (`check_layers.py`, `layers.toml`, `read_descriptors`), PLAY-dOrderedCharter-35 and -36 (`read_kind_schema`), DEPL-dBlankedReceipt-2 and -3 (`DESCRIPTOR_KEYS`, `CATALOG_JOINS`), TOOL-dWitnessedBar-11 and -45 (the leg factory, `exists:`), TOOL-dDeclaredLoop-12 (`loop.toml`, `needs_graph.py`), TOOL-dSafePassage-1 (`[[retired]]`), TOOL-dSafePassage-11 (`python-floor.txt`, `read_floor`), TOOL-dTotalRecall-1 (`record-kinds.toml`), each landed at `04fefcde5c`
- **hands-off** `DEPL-dShippedRelease-23` — S13's `kits` program segment, without which that unit's `item.kits.fixture` opens no program
- **hands-off** `DEPL-dShippedRelease-65` — `derive_version_findings`, which that unit gives every failure line of the deleted script (review id 30)
- **hands-off** `DEPL-dShippedRelease-66` — S9 and S10, the retirements that unit records for live specs (review id 58)
- **hands-off** `DEPL-dShippedRelease-67` — `read_kit_rows`, the order that unit's AC4 compares (review id 45)
- **hands-off** `DEPL-dShippedRelease-78` — the Readers, the wiring runner and the schema, which the minors batch repairs (review ids 5, 11, 20, 31, 32, 33, 40, 47, 54, 56, 59, 60, 61, 62, 67)
- **hands-off** `DEPL-dShippedRelease-100` — S9's two deleted scripts, which that unit records (review id 30)
- **hands-off** `DEPL-dShippedRelease-106` — the text and code which the round-2 minors batch repairs (review ids 10, 11, 56)

## 4. Design

### Evidence

Read at `04fefcde5c`.

- `git ls-files` finds 31 descriptors with 36 top-level keys, PINNED at `04fefcde5c`; selfcheck arm 3e,
  `tools/govkit/govkit.py#check_descriptor_keys`, refuses a key `DESCRIPTOR_KEYS` does not declare, in
  gov alone, and grades neither presence nor type.
- Selfcheck arms 5, 5b and 5c sit in `tools/govkit/govkit.py#selfcheck`; `#read_descriptors` there reads
  the registry, and `tools/run-gates/regen.py#read_descriptors` reads `tools/*/kit.toml` only.
- `tools/govkit/govkit.py#cmd_mint` is reached by `run_minter`, which announces two skips, no launcher
  and no deployer.
- Thirteen descriptors declare a `[check]` argv and eighteen declare `none`; ten of the thirteen
  duplicate a leg, and `policy`, `loop` and `runtime` do not, PINNED at `04fefcde5c`. The eleventh wiring
  leg, `agent-instructions wiring`, is a registry `[[exempt_leg]]` since its kit retired.
- `check-verdict-epoch.sh`'s `DELEGATES` names one path outside memory-tree's claim,
  `check-spec-tokens.py`, which is why `dates` exists (§8 F5).
- A candidate `requires` predicate, `resolve_kit_dir` calls naming another kit's home in a kit's own
  non-test files and absent from `requires` and `requires_if`, finds 55 edges over 15 kits, PINNED at
  `04fefcde5c` by a regex in the run's scratch. The pass re-derives them with
  `tools/playbook/check_layers.py#derive_resolver_edges`, which is handed every kit's home and reads the
  same calls outside the inline copies of shared primitives; every undeclared edge it found went to
  `resolves`, none to `requires`.

### The arms

| Arm | Red on | Source |
|---|---|---|
| population | zero descriptors: a refusal, never a green | `[gate]` |
| unknown key | a top-level key no `[[field]]` row names; a nested key stays selfcheck arm 3e's | `gap-tool-07` |
| required | a `required = "every"` field absent | layer-expansions:448 |
| type | a value off its `type` | `gap-tool-07` |
| records | a member with no registry row | layer-expansions:448 |
| policies | a member with no catalogue row | layer-expansions:448 |
| version | `version_from` absent, or `none` on a kit shipping bytes | layer-expansions:449 |
| requires | a literal `resolve_kit_dir` call, outside the inline copies of shared primitives, to the home of a kit whose id none of `requires`, `requires_if` or `resolves` names, from a file no `optional` row's `part` names | research-distribution-b's fifth check |
| resolves | a `resolves` id no such call reaches | `[derive]`, both ways |

`layer` and the point joins stay `check_layers.py`'s, and this gate does not re-grade them.

### The schema

```toml
# tools/playbook/kit-schema.toml
[kind]
name = "tool-kit"

[[field]]
name = "version_from"
shape = "scalar"
type = "table"
required = "every"

[[field]]
name = "records"          # each joined to tools/memory-tree/record-kinds.toml
shape = "set"
type = "list"
required = "optional"
```

`check_row_fields(rows, schema, where)` joins `check_rows` in `tools/playbook/row_checks.py`: the
unknown-key, required and type arms, generic over any `[[field]]` file (§8 F2). `read_schema_file(root,
rel, kind, field_keys)` in `tools/playbook/overlay_rows.py` parses the file and refuses as
`read_kind_schema` does today, which becomes its caller with the register's path and `FIELD_KEYS`; this
kind passes its own path and `FIELD_KEYS` plus `type` and `required`.

### The kind row

```toml
[[kind]]
tag = "kind.tool-kit"
owner = "dShippedRelease"
binds = ["principle.p16"]                    # as the landed row reads; not moved here
population = "{prefix}/*kit.toml"            # a tracked-path glob, the key's own grammar
factory = "python {prefix}/playbook/kit_factory.py new"
gate = "kit conformance"
```

### The version constants

| Entry | Carrier | Constant |
|---|---|---|
| `gate-lint` | `sh_hygiene.py` | `KIT_GATE_LINT_VERSION` |
| `check-agent-cap-restatement` | its script | `KIT_CHECK_AGENT_CAP_RESTATEMENT_VERSION` |
| `check-install-prefix` | its script | `KIT_CHECK_INSTALL_PREFIX_VERSION` |
| `check-line-length` | its script | `KIT_CHECK_LINE_LENGTH_VERSION` |
| `check-microformats` | its script | `KIT_CHECK_MICROFORMATS_VERSION` |
| `check-placeholders` | its script | `KIT_CHECK_PLACEHOLDERS_VERSION` |
| `check-testsuite-counts` | its script | `KIT_CHECK_TESTSUITE_COUNTS_VERSION` |

Each opens at `1.0`, and `mint` moves it from then on. Of the entries reading `none` today,
`check-kit-versions` retires and `playbook` ships no byte; `push-main` declares `PUSH_MAIN_VERSION`
already.

### The item

```toml
[[item]]
tag = "item.kits.version"
step = "step.test"
actor = "command:kits.version"
needs = ["item.test.merge"]
inputs = ["layer.distribution:the kit descriptors"]
allowance = "the prepared merge's version carriers"
returns = "none"
outcomes = ["minted", "clean", "skipped", "refused"]
witness = { class = "hook-record", by = "the version check's verdict at the push boundary" }
owner = "dShippedRelease"
routes = { minted = "item.test.select", clean = "item.test.select", skipped = "item.test.select", refused = "item.test.merge" }
```

`routes` is inline, since the tag index reads each row as one span. `refused` routes to
`item.test.merge`, whose own refusal names the minter's, as layer-expansions:456 states; nothing routes
to this row, which its need reaches, so the route makes no cycle. It owes no `[[command]]` row: a verb
there is one tag segment, and no landed item's command holds one.

### Inventory

| Minted | Kind | Naming cell |
|---|---|---|
| `tools/playbook/kit-schema.toml`, `tools/playbook/kit_factory.py`, `tools/run-gates/kit_wiring.py`, `help/kits.md` | files | none |
| `read_kit_rows`, `read_python_floor`, `check_row_fields`, `read_schema_file`, `read_check_rows`, `cmd_version`, `derive_version_findings` | functions | `py.function`, each OK by `--suggest` at `04fefcde5c` |
| `test_step_owed` | a function of `tools/govkit/upgrade_steps.py`, landed by TOOL-aSkippedRung-1 and extended here, not minted | `py.function` |
| `records`, `policies`, `resolves`, `dates`, `[check.gov]` | descriptor keys | none |
| `needs-kit` | an optional key of an `[[upgrade]]` row, landed by TOOL-aSkippedRung-1 and used here, not minted | none |
| `kit conformance`, `kit version (one check)`, `kit wiring (every descriptor's check)` | legs | none |
| the seven constants of §4 | constants | `sh.constant` or `py.constant`, screaming |
| `kits` | a `PROGRAM_SEGMENTS` member (S13) | none |
| `kits-no-step`, `end-on-kits-step` | `loop_lib.py` plants (S13) | none |
| `unclaimed` | a plant of `upgrade_steps.py fixture update` (AC11) | none |

### Migration

Additive on descriptors; an adopter's tree grades no descriptor key, and gov's `DESCRIPTOR_KEYS` gains
each (S2). An adopter's update drops the retired
legs from its manifest and its `check-kit-versions` claim through the `[[retired]]` row
(`tools/govkit/govkit.py#resolve_retired_kits`), and `tools/govkit/govkit.py#_cmd_update` reports a file
gov has stopped shipping and writes an order.

The same update walks the upgrade steps, and a step of a kit the target never claimed must not stop it.
`tools/govkit/upgrade_steps.py#test_step_owed`, which TOOL-aSkippedRung-1 landed, is the one answer to
whether a receipt owes a row, and `derive_pending_steps` there splits the rows `update` walks from those
it passes over by it. A row is owed where the claims hold the entry whose descriptor declares it and the
one kit more its optional `needs-kit` names. This unit adds the own-entry half and the claims of the
running `update`, under which a kit the same run gains counts as claimed; without them the receipt's own
`kits` answer. A `steps.toml` row belongs to no entry, so its `needs-kit` alone can hold it back. Every row
is owed over gov's own source-mode receipt and over a receipt with no `kits` list. A step not owed is
neither run nor recorded, one line of `update` names them all, a later walk asks it again once its kits
are claimed, and a rollback downs it only where the receipt records it `applied`. A `needs-kit` that is not
the id of a registry entry is refused. The freeze over landed rows leaves the key free, as it leaves
`needs-target`, so the two unattended dissolve steps of `tools/runtime/kit.toml`,
`runtime/unattended-hooks-to-packs` and `runtime/resume-tick-to-runtime`, carry
`needs-kit = "unattended"` and their program `tools/govkit/steps/unattended_dissolve.py` stays at its
landed bytes. `tools/govkit/upgrade_walk.py` leaves out, by name on a `not graded here` line, each step
`test_step_owed` does not owe over the kits release-0 claims and the default set, in every case but
`isolation`.

`tools/govkit/govkit.py#_cmd_update` lands a file gov moved from one kit to another. Where the receipt
rows of a renamed file's old source are another kit's alone, the rename decides its destination for that
kit only, so the kit that took the file over lands it as a new source. Every other rename keeps the
exclusion it had.

### Rollout

Live at landing. The leg set loses sixteen and gains three; each ceiling is measured at the pass.

### Files touched (estimate)

- `tools/playbook/kit-schema.toml` (new), `tools/playbook/kit_factory.py` (new): S1, S3, S4, S6
- `tools/playbook/row_checks.py`, `tools/playbook/overlay_rows.py`: `check_row_fields`, `read_schema_file`
- `tools/playbook/check_layers.py`: `derive_resolver_edges`, S3
- `tools/playbook/kinds.toml`, `tools/playbook/core-pending.txt`: S5
- `tools/playbook/kit.toml`, `tools/playbook/README.md`, `tools/playbook/instructions.toml`: S3, S9, S10, S12
- `tools/run-gates/kit_wiring.py` (new), `tools/run-gates/kit.toml`: S10
- `tools/govkit/govkit.py`, `tools/govkit/selftest.py`, `tools/govkit/registry.toml`,
  `tools/govkit/matrix.py`, `tools/govkit/subject-pins.tsv`: S8, S9, S10, and in the first two the
  step and rename rules of Migration
- `tools/govkit/upgrade_steps.py`, `tools/govkit/upgrade_walk.py`, `tools/runtime/kit.toml`,
  `help/upgrade-steps.md`, `help/runtime.md`: the step rule of Migration
- `tools/govkit/check_runbook_parity.py`: S9, whose retired entry carried no anchored runbook section, so
  the parity pin falls with it
- `tools/check-kit-versions.sh` (removed), `tools/govkit/entries/check-kit-versions.kit.toml`
  (removed), `tools/memory-tree/check-verdict-epoch.sh` (removed),
  `tools/memory-tree/check-verdict-epoch.test.sh` (removed), `tools/check-placeholders.sh`,
  `tools/check-placeholders.test.sh`: S9
- every descriptor under `tools/*/kit.toml` and `tools/govkit/entries/`: S2, S7, S10
- `tools/gate-lint/sh_hygiene.py`, `tools/check-agent-cap-restatement.sh`,
  `tools/check-install-prefix.sh`, `tools/check-line-length.sh`, `tools/check-microformats.sh`,
  `tools/check-testsuite-counts.sh`: S7
- `tools/push-main.sh`, `tools/push-main.test.sh`: S11
- `tools/memory-tree/import_walk.py`: S9
- `tools/loop/loop.toml`: S11
- `tools/loop/loop_lib.py`, `tools/loop/README.md`, `help/loop.md`: S13 and its `end` rule
- `tools/gate-legs.json`: rendered by `tools/run-gates/leg_factory.py` from the declarations
- `tools/run-gates/ceiling-evidence.txt`, `.memory-tree.conf`, `.governance/deploy.toml`,
  `memory/project/spawn-idiom-sites.txt`, `memory/project/substitution-fed-loops.txt`,
  `memory/project/testsuite-count-waivers.txt`, `memory/project/unarmed-branches.txt`: S9
- `help/kits.md` (new), `help/README.md`, `WIRE-INTO-PROJECT.md`, and the pages and prose the Readers of
  S8, S9 and S10 name: S12, S8, S9, S10
- `help/reference/kinds.md`: S5, the kinds page as rendered
- `.lexicon.conf`: S9, the verb offender pin its removals drain
- `memory/gotchas/adopter-migration-sweep.md`, `memory/gotchas/move-inventory-misses-readers-by-path.md`,
  `memory/gotchas/a-spelling-change-strands-its-readers.md`,
  `memory/gotchas/a-merge-of-the-default-branch-read-as-additions.md`: S9, each of which named a deleted script
- the widen records `2026-12-26-build-DEPL-dShippedRelease-10-widen-1` to `-widen-4` (new), of the
  shell-role, unarmed-branches and dead-path populations: S7, S9 and the arms of §7

### Alternatives rejected

- **The gate as more selfcheck arms.** Rejected by PLAY-dOrderedCharter-16's own test: govkit is an
  expansion, so the core's contract would live in the layer it constrains; and `selfcheck` runs
  nowhere an adopter is, which TOOL-dWitnessedBar-45 S3 requires of a shipped gate.
- **A `tools/lib` inline schema block shared by the leg, role and kit kinds.** Rejected by reading the
  three grammars: `role-schema.toml` keys rows on `key`, a leg's keys are a tuple in
  `tools/run-gates/leg_factory.py` with no schema file, and a third inline primitive for a thirty-line
  loop costs a parity row per site.
- **A shrink-only ledger for the undeclared `requires` edges.** It needs two more inline copies and a
  registration to hold a list that `resolves` states outright.
- **Folding `check-wiring.sh`'s install arms into govkit.** Rejected: govkit never reaches an adopter
  (its `[[exempt]]` row), so an adopter's SessionStart would lose its only in-tree report.

## 5. Production-readiness checklist

- security — no new secret, write or egress path: `--conform` reads, `kit_wiring.py` runs the argvs
  the bar's legs ran before it, and `new tool-kit` writes only under the named home and one registry row.
- perf / scale — `--conform` is one pass over every descriptor plus a detector walk of tracked kit
  files; `kit wiring` costs the sum of the legs it replaces, in one leg.
- error / empty / loading states — an empty population refuses; a missing registry prints `not
  graded here` naming the arm; a `[check]` that cannot resolve a token reds naming the kit.
- observability — one line per kit and per arm, on green and red.
- risks — one leg replaces eleven, so a red's attribution moves to the kit named in its line, and
  the legs' guards go; a wiring failure now costs the whole leg's run. The cost is measured at the
  pass and the ceiling states it.
- testing — the `--fixture --plant` cases of §6 and the arms of §7.
- migration — §4 "Migration".
- user docs — `help/kits.md`.

## 6. Acceptance criteria

- **AC1** — When `python kit_factory.py --conform` runs on the tree it exits 0 and prints the
  descriptor count; with `--fixture --plant unknown-key` it exits 1 naming the key and descriptor,
  and with `--plant missing-required` and `--plant wrong-type` likewise; with `--plant no-descriptors`
  it exits 2.
  Red when: an unvalidated key passes, or an empty population reads green.
  figure: the count is DERIVED at the run; 31 is PINNED at `04fefcde5c`, and S9 takes one out.
- **AC2** — When `--fixture --plant unresolved-record` and `--plant unresolved-policy` run, each exits
  1 naming the member; when the fixture's registries are absent it exits 0 printing `not graded here`
  for each of the two arms.
  Red when: a name no registry holds passes, or a missing registry reds a kit that cannot have it.
- **AC3** — When `--fixture --plant none-version` runs, a descriptor shipping one file under
  `version_from = { none = "x" }`, it exits 1 naming the entry; with a descriptor shipping nothing it
  exits 0.
  Red when: `none` passes on a kit that ships bytes.
- **AC4** — When `python core.py new tool-kit fixture-kit --layer layer.memory` runs in a scratch copy, the
  three files S4 names and the registry row exist and `python kit_factory.py --conform` exits 0 there; a
  second run exits non-zero naming the duplicate; `--layer layer.nosuch` exits non-zero.
  Red when: the factory writes a kit its own gate refuses.
  fixture: a scratch copy under `%TEMP%/<short-name>`; the tree holds none.
- **AC5** — When `--fixture --plant undeclared-edge` runs, a kit calling `resolve_kit_dir` on a
  sibling home it names nowhere, it exits 1 naming both; with `--plant stale-resolves` it exits 1
  naming the row.
  Red when: an undeclared sibling edge passes, or a declared one outlives its code.
- **AC6** — When `python core.py kinds` runs it names `kind.tool-kit` with its factory and gate, and
  `grep -c "kind.tool-kit" core-pending.txt` prints 0.
  Red when: the kind stays pending, or the gate leg's `enforces` lacks a `binds` tag.
- **AC7** — When `python kit_factory.py --list` runs it prints `memory-tree` before `memory-recall`;
  with `--fixture --plant requires-cycle` it exits non-zero naming the cycle.
  Red when: the order ignores `requires`, or a cycle falls back to alphabetical.
- **AC8** — When `python -c` calls `read_python_floor` on the tree it returns the
  `<major>.<minor>` that `python-floor.txt` holds; on a fixture whose file holds `3` it exits non-zero
  naming the file.
  Red when: a second floor is typed, or a malformed value reads as a floor.
  fixture: `tools/lib/python-floor.txt`, landed.
- **AC9** — When `python tools/govkit/govkit.py version` runs on the tree it exits 0; on a scratch
  repository with a shipped byte moved and no bump it exits 1 at `--base` and names the entry; with a
  marker one value behind its constant it exits 1 naming the file; with a malformed constant it exits
  1; with the template marker removed it exits 1.
  Red when: any of the five checks it folds is lost.
- **AC10** — When a scratch repository moves a path a descriptor lists under `dates` with no bump,
  `python tools/govkit/govkit.py version --base <rev>` exits 1 naming that entry.
  Red when: a delegate outside the kit's claim moves a verdict undated.
- **AC11** — When `git grep -c` runs for `kit version markers`, `kit epoch (shipped`,
  `verdict epoch (kit` and `playbook placeholder catalogue` over `tools/gate-legs.json`, each prints 0,
  and `python tools/govkit/govkit.py selfcheck` exits 0; on a fixture receipt claiming `check-kit-versions`
  and no unattended kit, `update` carries the claim out through the `[[retired]]` row, names on one line
  each step that does not apply, and exits 0; and
  `python tools/govkit/upgrade_steps.py fixture update --plant unclaimed` exits 0, the steps of the claimed
  and gained kits and of no kit `applied`, the others neither run nor recorded, and a file gov moved
  from one claimed kit to another at its new home.
  Red when: a retired leg survives, a receipt naming the entry refuses the update, a step of an unclaimed
  kit runs or stops the walk, or a file moved between two kits is left unlanded.
- **AC12** — When `python kit_wiring.py` runs on the tree it prints one line per descriptor carrying a
  `[check]` argv and exits 0;
  with one fixture descriptor's `[check]` exiting 1 it exits 1 naming that kit; in a fixture with no
  govkit a `[check.gov]` row is not read, and with one it replaces the argv.
  Red when: one kit's red is lost in the verdict, or gov's override leaks into an adopter's tree.
  figure: the count is DERIVED at the run; thirteen is PINNED at `04fefcde5c`.
- **AC13** — When `python loop_lib.py --check` runs it exits 0 with `item.kits.version` in the
  program; `grep -c "point.flow.version" layers.toml` prints at least 2, as it does at `04fefcde5c`; and a fixture with no govkit prints `slot point.flow.version · not-installed` naming the
  version check.
  Red when: the row fails the program check, or the fallback names a leg that no longer exists.
- **AC14** — When `python tools/loop/loop_lib.py --fixture --plant kits-no-step` runs, it exits 1
  naming the `item.kits.*` row that names no step; `--plant end-on-kits-step` exits 1 naming the
  `kits` row at a gov step that routes to `end`; and `python tools/loop/loop_lib.py --check` holds
  `item.kits.version` in `step.test`'s program.
  Red when: a `kits` row naming neither a step nor `none` passes, `end` passes on a step row, or
  `item.kits.version` leaves `step.test`.

## 7. Gates

`adopt instructions selftest` · `process-monitor census selftest` · `record door fixtures` · `push-main self-test` · `step-gate` · `core meta-check` · `micro-format gate selftest` · `line-length gate selftest` · `shell-hygiene selftest` · `kit/dogfood doc parity` · `recall floor` · `recall floor arms` · `run-gates canary` · `run-gates gov canary` · `measure-legs selftest` · `govkit selftest` · `placeholder-catalogue self-test` · `transition-audit arms` · `straggler-guard arms` · `govkit refusal join` · `govkit acceptance matrix` · `playbook render selftest` · `policy fixtures` · `govkit selfcheck` · `run-gates adopter e2e` · `python resolver (behaviour + inline parity + idiom ban)` · `kit placeholders (a declared token its adopter substitutes)` · `spec tokens (a spec's own names resolve)` · `memory hygiene` · `lexicon naming predicates`

New arm: tools/playbook/adopt-playbook.sh · covers AC1 AC2 AC3 AC4 AC5 AC6 AC7 AC8 · the playbook-render selftest runs `kit_factory.py --fixture` under every plant, its failing case `unknown-key` · none
New arm: tools/govkit/selftest.py · covers AC9 AC10 AC11 · scratch repositories for the five folded checks and a `dates` move, its failing case a moved shipped byte with no bump; the D-arm plants of 5, 5b and 5c move here, and `check_step_walk` gains the `unclaimed` plant, red where every step applies · none
New arm: tools/run-gates/adopt-run-gates.test.sh · covers AC12 · a scratch target applied with two kits, one `[check]` staged to exit 1 · none
New arm: tools/loop/loop_lib.py · covers AC13 AC14 · `check_program` over a fixture row whose route names no item, and S13's two plants, staged against a `PROGRAM_SEGMENTS` without `kits` · none

## 8. Open questions

- **F1 — Where the gate lives.** Options: (a) `tools/playbook/`, a core home beside `check_layers.py`;
  (b) new selfcheck arms in govkit; (c) a new kit. layer-expansions:446 says "kit conformance, core",
  PLAY-dOrderedCharter-16 rejected a core contract inside govkit, and (c) is a new install location,
  veto 2. RESOLVED (agent, 2026-10-30, delegated): (a), rung 3, the survivor that runs at an adopter. widens: none · relaxes: none
- **F2 — What is extracted at the kit schema.** It is the fourth `[kind]` and `[[field]]` file, after
  `item-schema.toml`, `leg-schema.toml` and `role-schema.toml`. Options: (a) one generic
  `check_row_fields` beside `read_kind_schema`, every kit schema read through that one reader; (b) a
  `tools/lib` inline block re-pointing the leg and role kinds; (c) a copy of `load_role_schema`. A kit
  may not import a sibling kit (TOOL-dGroundRules-1 §4), so (a) serves the playbook kit's kinds and
  leaves `leg_factory.py` and `roles_lib.py` their own reads; (b) fails on `role-schema.toml`'s
  different row key; (c) is what `[reuse]` forbids. RESOLVED (agent, 2026-10-30, delegated): (a), rung 3. widens: none · relaxes: none
- **F3 — Which P28 fields stay on a descriptor.** layer-expansions:448 lists `layers`, `declares`,
  `uses`, `records`, `policies` and `units`, while PLAY-dOrderedCharter-16 S2 and §8 F2 chose one
  `layer` key and rows on `layers.toml`, and PLAY-dOrderedCharter-9 per-kit `instructions.toml`.
  Options: (a) `records` and `policies` here, the others where the landed parents put them; (b) all
  six on descriptors, restating two parents. (b) spells one fact twice. RESOLVED (agent, 2026-10-30, delegated): (a), rung 3, `[one-fact]`. widens: none · relaxes: none
- **F4 — The ten `version_from = {none}` entries.** Options: (a) refuse `none` now and give nine a
  constant, the tenth retiring; (b) leave them until the first release. layer-expansions:449 states
  the rule and `gap-deploy-11` counts the ten as a defect. RESOLVED (agent, 2026-10-30, delegated): (a), rung 1. widens: none · relaxes: none
- **F5 — The one version check against `gap-tool-02`'s five.** Options: (a) one function behind one
  leg, the four other checks and arm 5c retired, `check-verdict-epoch.sh` included, with a descriptor
  `dates` key carrying its out-of-claim delegates; (b) keep that script beside a new check. Under (b)
  the gap stays open. PLAY-dOrderedCharter-16 AC1 pins the script's stdout across that unit's own
  lift, an observation made at its pass, so a later retirement contradicts nothing it states;
  TOOL-dTrueNorth-25 S2's closure rule survives as the whole kit's shipped set plus `dates`. RESOLVED (agent, 2026-10-30, delegated): (a), rung 1, `gap-tool-02` and fates:107, :177. widens: none · relaxes: none · grants: PLAY-dClosedLoop-3 the retirement of the `check-kit-versions` entry and four legs
- **F6 — The one wiring verdict.** Options: (a) one leg iterating `[check]`, `check-wiring.sh` staying
  as the session repair tool; (b) also folding its install arms into govkit, as fates records; (c)
  keep the eleven legs. (c) leaves the gap. (b) strips an adopter of its only in-tree report, since
  govkit does not ship, and TOOL-dWellOiledMachine-10 extends that script. RESOLVED (agent, 2026-10-30, delegated): (a), rung 3. widens: none · relaxes: none
- **F7 — How gov's `--aliases claude` survives one iterator.** Options: (a) a `[check.gov]` table
  mirroring TOOL-dWitnessedBar-11's `[gate_leg.gov]`; (b) a default change in the adopter. (b) moves
  an adopter's behaviour to suit gov. RESOLVED (agent, 2026-10-30, delegated): (a), rung 3. widens: none · relaxes: none
- **F8 — `requires` closure over a tree with 21 undeclared edges.** Options: (a) a `resolves` key
  declaring soft edges, the arm both ways, each edge read at the pass and sent to `requires` only
  where a miss refuses; (b) a shrink-only ledger; (c) drop the arm. (c) loses research-distribution-b's
  fifth check; (b) is heavier for the same list. RESOLVED (agent, 2026-10-30, delegated): (a), rung 3. widens: none · relaxes: none
- **F9 — Where a Distribution item's row lives.** Options: (a) `tools/loop/loop.toml`, owner
  dShippedRelease, the point on `layers.toml`; (b) a row in `tools/govkit/`. `check_program` reads one
  file, and the slot is `point.flow.version` (PLAY-dOrderedCharter-17 §4). The tag's middle segment is
  the packet's node name, a program rather than a step, and `step = "step.test"` carries the step;
  TOOL-dDeclaredLoop-12's `check_program` binds no tag segment to `step`. RESOLVED (agent, 2026-10-30, delegated): (a), rung 3, pin C1's row home. widens: none · relaxes: none
  At HEAD `04fefcde5c` `tools/loop/loop_lib.py#check_program` does bind it: a tag's middle segment is a
  gov step or a `PROGRAM_SEGMENTS` member, so S13's `kits` segment is what holds this row at
  `step.test`.
- **F10 — How the kit schema is read.** The landed `read_kind_schema` needs a `schema` key on the kind's
  row and refuses the keys `type` and `required`. Options: (a) factor its file half into
  `read_schema_file`; (b) give `kind.tool-kit` a `schema` key, which opens the overlay to rows S1
  refuses; (c) a second parser, which `[reuse]` forbids. RESOLVED (agent, 2026-12-26, delegated): (a), rung 3, F2's
  one reader kept. widens: none · relaxes: none
- **F11 — Two lists of the top-level keys, `DESCRIPTOR_KEYS` having landed in gov.** Options: (a) keep the
  unknown-key arm on the schema, which an adopter's tree can run, and join the two by one row of
  `tools/govkit/selftest.py#CATALOG_JOINS`; (b) drop the arm, which fails AC1; (c) derive
  `DESCRIPTOR_KEYS` from the schema, which a scratch gov with no playbook kit cannot load. RESOLVED (agent, 2026-12-26, delegated): (a), rung 3, veto 1 on
  (b). widens: none · relaxes: none
- **F12 — What `[check.gov]` holds, the `agent-instructions` kit being retired.** Options: (a)
  `playbook-render` carries it, its argv `render_playbook.py --check-render --scope entry-files --aliases
  claude`, the charter compare staying with the leg `instruction render (one renderer of record)`; (b) no
  table, which fails AC12; (c) keep the exempt leg beside S10's, two verdicts. RESOLVED (agent, 2026-12-26, delegated): (a), rung 3, F7's own table given a member. widens:
  none · relaxes: none

## 9. Revision log

- rev-1 · 2026-10-30 · initial draft, from the packet's Items 10, `gap-tool-02`, `gap-tool-07`,
  layer-expansions:441-456, research-distribution-a:158-175, research-distribution-b:100-115, scout
  E's rows and disagreements 11-14, and the spec brief's I3.
- rev-2 · 2026-10-30 · §3 · the Edges gain the mirror of each edge the round-1 spec audit's promoted units declare toward this unit (units 65, 66, 67, 78); no scope, design or criterion moved. The pair with unit 17 is restated on what it still carries.
- rev-3 · 2026-11-01 · §3 · the Edges gain the mirror of each edge the round-2 spec audit's promoted units declare toward this unit (units 100, 106); no scope, design or criterion moved.
- rev-4 · 2026-11-04 · S1, S4, S5, S12, AC4, AC6 · the kind tag `kind.kit` becomes `kind.tool-kit` and the factory `core.py new kit` becomes `core.py new tool-kit`, in those items, the Goal, the Design section's kind-row block and the readiness checklist. AC6's grep now counts `kind.tool-kit`, since the old spelling would print 0 for no reason. The reuse audit's recall-terms line keeps `kind.kit`, the query as it was run, and the schema's `name = "kit"` and every plain-prose kit stay. Cause: PLAY-dOrderedCharter-65 renamed the kind, and this is an outside write recorded by dOrderedCharter under `2026-11-04-prompt-PLAY-dOrderedCharter-65-kind-rename-fold-brief`; no other meaning moved.
- rev-5 · 2026-11-12 · S10 · the agent-instructions kit's descriptor leaves the S10 Readers list, since PLAY-dOrderedCharter-31 retired that kit and no reader spells it; no scope, design or criterion moved.
- rev-6 · 2026-12-03 · §7 · the leg line drops `agent-instructions self-test`, a leg PLAY-dOrderedCharter-31 retired with its kit, whose check the line's `playbook render selftest` now carries, as the spec-token checker named it at 7c685cecc, by the brief 2026-12-03-prompt-DEPL-dShippedRelease-1-spec-tokens-brief; nothing else moved.
- rev-7 · 2026-12-04 · §2 S13 · §3 Edges · §4 Inventory, Files touched · §6 AC14 · §7 · §8 F9 · DEPL-dShippedRelease-7 §8 F6's ask to dDeclaredLoop is withdrawn and S13 builds the `kits` program segment in `check_program`, admitting TOOL-dLinkedLibrary-8 S13's `end` on a step-less `item.kits.*` row and holding `item.kits.version` in `step.test`, observed by AC14, by the brief 2026-12-04-prompt-DEPL-dShippedRelease-3-askfold-brief and the record 2026-12-04-build-DEPL-dShippedRelease-1-askfold, rows 7.
- rev-8 · 2026-12-26 · §1 to §8, §10 · re-grounded on HEAD `04fefcde5c`: the parents read as landed, line citations become symbols, F10, F11 and F12 are added, `dates` replaces `version_from.delegates`, the step gate's surfaces and the core-pending rows are owed, `agent-instructions` and `push-main` leave the constants, and the leg line gains the legs the write set trips, by the brief 2026-12-26-prompt-DEPL-dShippedRelease-1-reground-brief.
- rev-9 · 2026-12-26 · §2 S1, S2, S3, S4, S10 · §4 Evidence, The arms, Files touched · §6 AC4 · §7 · the deviation records of the pass `798b75cb79` are folded in: `2026-12-26-build-DEPL-dShippedRelease-10-deviation-782` (S1's `type` may be a list), `2026-12-26-build-DEPL-dShippedRelease-10-deviation-783` (S4 and AC4, three files and a row), `2026-12-26-build-DEPL-dShippedRelease-10-deviation-784` (the arms read `resolve_kit_dir` calls and `resolves` holds ids), `2026-12-26-build-DEPL-dShippedRelease-10-deviation-785` (the leg's `precommit` and `--kits`), `2026-12-26-build-DEPL-dShippedRelease-10-deviation-786` (`exempt_leg` asks each failing kit) and `2026-12-26-build-DEPL-dShippedRelease-10-deviation-787` (the paths beyond Files touched, `.lexicon.conf` among them, whose guard adds `lexicon naming predicates` to the leg line), by the brief 2026-12-26-prompt-DEPL-dShippedRelease-10-fold; no status, criterion label or number moved.
- rev-10 · 2026-12-26 · §4 Inventory, Migration, Files touched · §6 AC11 · §7 · the deviation records of the two fix passes `7f31c0c075` and `dbc0ab3d75` are folded in as the code stands after the second: `2026-12-26-build-DEPL-dShippedRelease-10-deviation-788` (the runbook parity pin and `help/runtime.md`; its edit to the unattended dissolve program was undone by the second pass and is not folded), `2026-12-26-build-DEPL-dShippedRelease-10-deviation-789` (a step applies by the kits a target claims, through `needs-kits`, and the walk harness leaves the others out) and `2026-12-26-build-DEPL-dShippedRelease-10-deviation-790` (`update` lands a file gov moved from one kit to another), by the brief 2026-12-26-prompt-DEPL-dShippedRelease-10-fold-2; no status, criterion label or number moved.
- rev-11 · 2026-12-28 · §4 Inventory, Migration · the deviation record `2026-12-28-build-DEPL-dShippedRelease-10-deviation-1083` is folded in as the code stands at the merge of main `31f432ffd3`: TOOL-aSkippedRung-1's landed key `needs-kit`, naming one kit, and its predicate `test_step_owed` replace this unit's `needs-kits` and `derive_unclaimed_steps`, and this unit's own-entry rule, running-update claims and printed line join them, by the brief 2026-12-28-prompt-DEPL-dShippedRelease-10-fold; no status, criterion label or number moved.

## 10. Reuse audit

The seams extended are `tools/playbook/overlay_rows.py#read_kind_schema`, `read_descriptors` and the
`probe` detector of `check_layers.py`, `core.py new` and the kinds register,
`tools/govkit/govkit.py#derive_epoch_state`, `#derive_marker_basis` and `#check_descriptor_keys` there, and
`tools/run-gates/regen.py#read_descriptors` with `#resolve_argv`. The scout's record,
`2026-10-30-build-DEPL-dShippedRelease-9-reuse-scout-e.md`, found no existing seam for the schema check;
the nearest landed since is `check_descriptor_keys`, which §8 F11 joins. Scout
E's row holds at source with these corrections: `kit-schema.toml` is the fourth schema of the shape, not the third, since
`item-schema.toml` (TOOL-dDeclaredLoop-24 S2) came first; arm 5b exists, which the gap does not count; `check-verdict-epoch.sh`'s `DELEGATES` reaches outside the kit, so `derive_epoch_state`
alone does not subsume it; and the recall hit calling the fold "selfcheck arms plus a P28 arm"
(research-distribution-b:92) was overtaken by PLAY-dOrderedCharter-16's rejected alternative.

Recall terms used: `python tools/memory-recall/query.py "how does a kit factory and conformance gate validate descriptor keys and one version check" --terms "kit.toml descriptor factory conformance gate kind.kit selfcheck version_from lockstep check-kit-versions wiring verdict P28"`
