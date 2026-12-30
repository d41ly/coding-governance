# DEPL-dShippedRelease-95 — `check_unleased` reads the hand-over's epoch, so a spec run's close survives its build run

**Status:** CLOSED · rev-7 · 2026-12-28 · node d · Tier-2 · base 04fefcde · streams deployer · order 12 · advances DEPL-dShippedRelease-32 · closes DEPL-dShippedRelease-159 DEPL-dShippedRelease-161

**Derived:** PLAY-dClosedLoop-2

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-10-30-build-DEPL-dShippedRelease-1-agent-ledger.md](../build/2026-10-30-build-DEPL-dShippedRelease-1-agent-ledger.md) | log | DEPL-dShippedRelease-1 DEPL-dShippedRelease-2 DEPL-dShippedRelease-3 DEPL-dShippedRelease-4 DEPL-dShippedRelease-5 DEPL-dShippedRelease-6 DEPL-dShippedRelease-7 DEPL-dShippedRelease-8 DEPL-dShippedRelease-9 DEPL-dShippedRelease-10 DEPL-dShippedRelease-11 DEPL-dShippedRelease-12 DEPL-dShippedRelease-13 DEPL-dShippedRelease-14 DEPL-dShippedRelease-15 DEPL-dShippedRelease-16 DEPL-dShippedRelease-17 DEPL-dShippedRelease-18 DEPL-dShippedRelease-19 DEPL-dShippedRelease-20 DEPL-dShippedRelease-21 DEPL-dShippedRelease-22 DEPL-dShippedRelease-23 DEPL-dShippedRelease-24 DEPL-dShippedRelease-25 DEPL-dShippedRelease-26 DEPL-dShippedRelease-27 DEPL-dShippedRelease-28 DEPL-dShippedRelease-29 DEPL-dShippedRelease-30 DEPL-dShippedRelease-31 DEPL-dShippedRelease-49 DEPL-dShippedRelease-50 DEPL-dShippedRelease-51 DEPL-dShippedRelease-52 DEPL-dShippedRelease-53 DEPL-dShippedRelease-54 DEPL-dShippedRelease-55 DEPL-dShippedRelease-56 DEPL-dShippedRelease-57 DEPL-dShippedRelease-58 DEPL-dShippedRelease-59 DEPL-dShippedRelease-60 DEPL-dShippedRelease-61 DEPL-dShippedRelease-62 DEPL-dShippedRelease-63 DEPL-dShippedRelease-64 DEPL-dShippedRelease-65 DEPL-dShippedRelease-66 DEPL-dShippedRelease-67 DEPL-dShippedRelease-68 DEPL-dShippedRelease-69 DEPL-dShippedRelease-70 DEPL-dShippedRelease-71 DEPL-dShippedRelease-72 DEPL-dShippedRelease-73 DEPL-dShippedRelease-74 DEPL-dShippedRelease-75 DEPL-dShippedRelease-76 DEPL-dShippedRelease-77 DEPL-dShippedRelease-78 DEPL-dShippedRelease-79 DEPL-dShippedRelease-80 DEPL-dShippedRelease-81 DEPL-dShippedRelease-82 DEPL-dShippedRelease-83 DEPL-dShippedRelease-84 DEPL-dShippedRelease-85 DEPL-dShippedRelease-86 DEPL-dShippedRelease-87 DEPL-dShippedRelease-88 DEPL-dShippedRelease-89 DEPL-dShippedRelease-90 DEPL-dShippedRelease-91 DEPL-dShippedRelease-92 DEPL-dShippedRelease-93 DEPL-dShippedRelease-94 DEPL-dShippedRelease-96 DEPL-dShippedRelease-97 DEPL-dShippedRelease-98 DEPL-dShippedRelease-99 DEPL-dShippedRelease-100 DEPL-dShippedRelease-101 DEPL-dShippedRelease-102 DEPL-dShippedRelease-103 DEPL-dShippedRelease-104 DEPL-dShippedRelease-105 DEPL-dShippedRelease-106 DEPL-dShippedRelease-108 DEPL-dShippedRelease-109 DEPL-dShippedRelease-110 DEPL-dShippedRelease-111 DEPL-dShippedRelease-112 DEPL-dShippedRelease-113 DEPL-dShippedRelease-114 DEPL-dShippedRelease-115 DEPL-dShippedRelease-116 DEPL-dShippedRelease-117 DEPL-dShippedRelease-118 DEPL-dShippedRelease-119 DEPL-dShippedRelease-120 DEPL-dShippedRelease-121 DEPL-dShippedRelease-122 DEPL-dShippedRelease-123 DEPL-dShippedRelease-124 DEPL-dShippedRelease-125 DEPL-dShippedRelease-126 DEPL-dShippedRelease-127 DEPL-dShippedRelease-128 DEPL-dShippedRelease-129 DEPL-dShippedRelease-130 DEPL-dShippedRelease-131 DEPL-dShippedRelease-132 DEPL-dShippedRelease-133 DEPL-dShippedRelease-134 DEPL-dShippedRelease-135 DEPL-dShippedRelease-136 DEPL-dShippedRelease-137 DEPL-dShippedRelease-138 DEPL-dShippedRelease-140 DEPL-dShippedRelease-141 DEPL-dShippedRelease-142 DEPL-dShippedRelease-143 DEPL-dShippedRelease-144 DEPL-dShippedRelease-145 DEPL-dShippedRelease-178 DEPL-dShippedRelease-179 |
| [2026-11-01-build-DEPL-dShippedRelease-79-round2-disposal-return.md](../build/2026-11-01-build-DEPL-dShippedRelease-79-round2-disposal-return.md) | research | DEPL-dShippedRelease-79 DEPL-dShippedRelease-80 DEPL-dShippedRelease-81 DEPL-dShippedRelease-82 DEPL-dShippedRelease-83 DEPL-dShippedRelease-84 DEPL-dShippedRelease-85 DEPL-dShippedRelease-86 DEPL-dShippedRelease-87 DEPL-dShippedRelease-88 DEPL-dShippedRelease-89 DEPL-dShippedRelease-90 DEPL-dShippedRelease-91 DEPL-dShippedRelease-92 DEPL-dShippedRelease-93 DEPL-dShippedRelease-94 DEPL-dShippedRelease-96 DEPL-dShippedRelease-97 DEPL-dShippedRelease-98 DEPL-dShippedRelease-99 DEPL-dShippedRelease-100 DEPL-dShippedRelease-101 DEPL-dShippedRelease-102 DEPL-dShippedRelease-103 DEPL-dShippedRelease-104 DEPL-dShippedRelease-105 DEPL-dShippedRelease-106 |
| [2026-11-03-build-DEPL-dShippedRelease-1-crosscheck-returns.md](../build/2026-11-03-build-DEPL-dShippedRelease-1-crosscheck-returns.md) | research | DEPL-dShippedRelease-1 DEPL-dShippedRelease-4 |
| [2026-12-26-build-DEPL-dShippedRelease-1-role-metrics.tsv](../build/2026-12-26-build-DEPL-dShippedRelease-1-role-metrics.tsv) | log | DEPL-dShippedRelease-1 DEPL-dShippedRelease-2 DEPL-dShippedRelease-3 DEPL-dShippedRelease-4 DEPL-dShippedRelease-5 DEPL-dShippedRelease-6 DEPL-dShippedRelease-7 DEPL-dShippedRelease-8 DEPL-dShippedRelease-9 DEPL-dShippedRelease-10 DEPL-dShippedRelease-11 DEPL-dShippedRelease-12 DEPL-dShippedRelease-13 DEPL-dShippedRelease-14 DEPL-dShippedRelease-15 DEPL-dShippedRelease-16 DEPL-dShippedRelease-17 DEPL-dShippedRelease-18 DEPL-dShippedRelease-19 DEPL-dShippedRelease-20 DEPL-dShippedRelease-21 DEPL-dShippedRelease-22 DEPL-dShippedRelease-23 DEPL-dShippedRelease-24 DEPL-dShippedRelease-25 DEPL-dShippedRelease-26 DEPL-dShippedRelease-27 DEPL-dShippedRelease-28 DEPL-dShippedRelease-29 DEPL-dShippedRelease-30 DEPL-dShippedRelease-31 DEPL-dShippedRelease-49 DEPL-dShippedRelease-50 DEPL-dShippedRelease-51 DEPL-dShippedRelease-52 DEPL-dShippedRelease-53 DEPL-dShippedRelease-54 DEPL-dShippedRelease-55 DEPL-dShippedRelease-56 DEPL-dShippedRelease-57 DEPL-dShippedRelease-58 DEPL-dShippedRelease-59 DEPL-dShippedRelease-60 DEPL-dShippedRelease-61 DEPL-dShippedRelease-62 DEPL-dShippedRelease-63 DEPL-dShippedRelease-64 DEPL-dShippedRelease-65 DEPL-dShippedRelease-66 DEPL-dShippedRelease-67 DEPL-dShippedRelease-68 DEPL-dShippedRelease-69 DEPL-dShippedRelease-70 DEPL-dShippedRelease-71 DEPL-dShippedRelease-72 DEPL-dShippedRelease-73 DEPL-dShippedRelease-74 DEPL-dShippedRelease-75 DEPL-dShippedRelease-76 DEPL-dShippedRelease-77 DEPL-dShippedRelease-78 DEPL-dShippedRelease-79 DEPL-dShippedRelease-80 DEPL-dShippedRelease-81 DEPL-dShippedRelease-82 DEPL-dShippedRelease-83 DEPL-dShippedRelease-84 DEPL-dShippedRelease-85 DEPL-dShippedRelease-86 DEPL-dShippedRelease-87 DEPL-dShippedRelease-88 DEPL-dShippedRelease-89 DEPL-dShippedRelease-90 DEPL-dShippedRelease-91 DEPL-dShippedRelease-92 DEPL-dShippedRelease-93 DEPL-dShippedRelease-94 DEPL-dShippedRelease-96 DEPL-dShippedRelease-97 DEPL-dShippedRelease-98 DEPL-dShippedRelease-99 DEPL-dShippedRelease-100 DEPL-dShippedRelease-101 DEPL-dShippedRelease-102 DEPL-dShippedRelease-103 DEPL-dShippedRelease-104 DEPL-dShippedRelease-105 DEPL-dShippedRelease-106 DEPL-dShippedRelease-108 DEPL-dShippedRelease-109 DEPL-dShippedRelease-110 DEPL-dShippedRelease-111 DEPL-dShippedRelease-112 DEPL-dShippedRelease-113 DEPL-dShippedRelease-114 DEPL-dShippedRelease-115 DEPL-dShippedRelease-116 DEPL-dShippedRelease-117 DEPL-dShippedRelease-118 DEPL-dShippedRelease-119 DEPL-dShippedRelease-120 DEPL-dShippedRelease-121 DEPL-dShippedRelease-122 DEPL-dShippedRelease-123 DEPL-dShippedRelease-124 DEPL-dShippedRelease-125 DEPL-dShippedRelease-126 DEPL-dShippedRelease-127 DEPL-dShippedRelease-128 DEPL-dShippedRelease-129 DEPL-dShippedRelease-130 DEPL-dShippedRelease-131 DEPL-dShippedRelease-132 DEPL-dShippedRelease-133 DEPL-dShippedRelease-134 DEPL-dShippedRelease-135 DEPL-dShippedRelease-136 DEPL-dShippedRelease-137 DEPL-dShippedRelease-138 DEPL-dShippedRelease-140 DEPL-dShippedRelease-141 DEPL-dShippedRelease-142 DEPL-dShippedRelease-143 DEPL-dShippedRelease-144 DEPL-dShippedRelease-145 DEPL-dShippedRelease-178 DEPL-dShippedRelease-179 |
| [2026-12-28-build-DEPL-dShippedRelease-95-1-acceptance-ledger.md](../build/2026-12-28-build-DEPL-dShippedRelease-95-1-acceptance-ledger.md) | log | — |
| [2026-12-28-build-DEPL-dShippedRelease-95-deviation-950.md](../build/2026-12-28-build-DEPL-dShippedRelease-95-deviation-950.md) | deviation | — |
| [2026-12-28-build-DEPL-dShippedRelease-95-deviation-951.md](../build/2026-12-28-build-DEPL-dShippedRelease-95-deviation-951.md) | deviation | — |
| [2026-12-28-build-DEPL-dShippedRelease-95-deviation-952.md](../build/2026-12-28-build-DEPL-dShippedRelease-95-deviation-952.md) | deviation | — |
| [2026-12-28-build-DEPL-dShippedRelease-95-deviation-953.md](../build/2026-12-28-build-DEPL-dShippedRelease-95-deviation-953.md) | deviation | — |
| [2026-12-28-build-DEPL-dShippedRelease-95-deviation-954.md](../build/2026-12-28-build-DEPL-dShippedRelease-95-deviation-954.md) | deviation | — |
| [2026-12-28-build-DEPL-dShippedRelease-95-widen-35.md](../build/2026-12-28-build-DEPL-dShippedRelease-95-widen-35.md) | widen | — |
| [2026-12-28-build-DEPL-dShippedRelease-95-widen-36.md](../build/2026-12-28-build-DEPL-dShippedRelease-95-widen-36.md) | widen | — |
| [2026-11-03-prompt-DEPL-dShippedRelease-1-parents-crosscheck.md](../prompts/2026-11-03-prompt-DEPL-dShippedRelease-1-parents-crosscheck.md) | research | DEPL-dShippedRelease-1 DEPL-dShippedRelease-4 DEPL-dShippedRelease-5 DEPL-dShippedRelease-6 DEPL-dShippedRelease-11 DEPL-dShippedRelease-12 DEPL-dShippedRelease-15 DEPL-dShippedRelease-30 DEPL-dShippedRelease-58 DEPL-dShippedRelease-68 DEPL-dShippedRelease-69 DEPL-dShippedRelease-78 DEPL-dShippedRelease-94 DEPL-dShippedRelease-123 DEPL-dShippedRelease-125 DEPL-dShippedRelease-129 DEPL-dShippedRelease-138 DEPL-dShippedRelease-144 |
| [2026-11-03-prompt-DEPL-dShippedRelease-95-1-spec-reviewer.md](../prompts/2026-11-03-prompt-DEPL-dShippedRelease-95-1-spec-reviewer.md) | journal | — |
| [2026-12-26-prompt-DEPL-dShippedRelease-95-1-spec-writer.md](../prompts/2026-12-26-prompt-DEPL-dShippedRelease-95-1-spec-writer.md) | log | — |
| [2026-12-27-prompt-DEPL-dShippedRelease-95-build-brief.md](../prompts/2026-12-27-prompt-DEPL-dShippedRelease-95-build-brief.md) | research | — |
| [2026-12-28-prompt-DEPL-dShippedRelease-95-1-prompt-writer.md](../prompts/2026-12-28-prompt-DEPL-dShippedRelease-95-1-prompt-writer.md) | log | — |
| [2026-12-28-prompt-DEPL-dShippedRelease-95-2-spec-writer.md](../prompts/2026-12-28-prompt-DEPL-dShippedRelease-95-2-spec-writer.md) | log | — |
| [2026-12-28-prompt-DEPL-dShippedRelease-95-fold.md](../prompts/2026-12-28-prompt-DEPL-dShippedRelease-95-fold.md) | research | — |
| [2026-11-01-review-DEPL-dShippedRelease-79-spec-audit-round1.md](../reviews/2026-11-01-review-DEPL-dShippedRelease-79-spec-audit-round1.md) | spec-audit | DEPL-dShippedRelease-100 DEPL-dShippedRelease-81 DEPL-dShippedRelease-82 DEPL-dShippedRelease-93 DEPL-dShippedRelease-103 DEPL-dShippedRelease-92 DEPL-dShippedRelease-94 DEPL-dShippedRelease-79 DEPL-dShippedRelease-80 DEPL-dShippedRelease-83 DEPL-dShippedRelease-84 DEPL-dShippedRelease-85 DEPL-dShippedRelease-90 DEPL-dShippedRelease-86 DEPL-dShippedRelease-91 DEPL-dShippedRelease-105 DEPL-dShippedRelease-101 DEPL-dShippedRelease-102 DEPL-dShippedRelease-104 DEPL-dShippedRelease-96 DEPL-dShippedRelease-97 DEPL-dShippedRelease-98 DEPL-dShippedRelease-99 DEPL-dShippedRelease-87 DEPL-dShippedRelease-88 DEPL-dShippedRelease-89 DEPL-dShippedRelease-106 |
| [2026-12-30-review-DEPL-dShippedRelease-1-closing-diff-review-area-a-round1.md](../reviews/2026-12-30-review-DEPL-dShippedRelease-1-closing-diff-review-area-a-round1.md) | diff-review | DEPL-dShippedRelease-1 DEPL-dShippedRelease-2 DEPL-dShippedRelease-3 DEPL-dShippedRelease-4 DEPL-dShippedRelease-5 DEPL-dShippedRelease-6 DEPL-dShippedRelease-7 DEPL-dShippedRelease-8 DEPL-dShippedRelease-9 DEPL-dShippedRelease-10 DEPL-dShippedRelease-11 DEPL-dShippedRelease-12 DEPL-dShippedRelease-13 DEPL-dShippedRelease-14 DEPL-dShippedRelease-15 DEPL-dShippedRelease-16 DEPL-dShippedRelease-17 DEPL-dShippedRelease-18 DEPL-dShippedRelease-19 DEPL-dShippedRelease-20 DEPL-dShippedRelease-21 DEPL-dShippedRelease-22 DEPL-dShippedRelease-23 DEPL-dShippedRelease-24 DEPL-dShippedRelease-25 DEPL-dShippedRelease-26 DEPL-dShippedRelease-27 DEPL-dShippedRelease-28 DEPL-dShippedRelease-29 DEPL-dShippedRelease-30 DEPL-dShippedRelease-31 DEPL-dShippedRelease-49 DEPL-dShippedRelease-50 DEPL-dShippedRelease-51 DEPL-dShippedRelease-52 DEPL-dShippedRelease-53 DEPL-dShippedRelease-54 DEPL-dShippedRelease-55 DEPL-dShippedRelease-56 DEPL-dShippedRelease-57 DEPL-dShippedRelease-58 DEPL-dShippedRelease-59 DEPL-dShippedRelease-60 DEPL-dShippedRelease-61 DEPL-dShippedRelease-62 DEPL-dShippedRelease-63 DEPL-dShippedRelease-64 DEPL-dShippedRelease-65 DEPL-dShippedRelease-66 DEPL-dShippedRelease-67 DEPL-dShippedRelease-68 DEPL-dShippedRelease-69 DEPL-dShippedRelease-70 DEPL-dShippedRelease-71 DEPL-dShippedRelease-72 DEPL-dShippedRelease-73 DEPL-dShippedRelease-74 DEPL-dShippedRelease-75 DEPL-dShippedRelease-76 DEPL-dShippedRelease-77 DEPL-dShippedRelease-78 DEPL-dShippedRelease-79 DEPL-dShippedRelease-80 DEPL-dShippedRelease-81 DEPL-dShippedRelease-82 DEPL-dShippedRelease-83 DEPL-dShippedRelease-84 DEPL-dShippedRelease-85 DEPL-dShippedRelease-86 DEPL-dShippedRelease-87 DEPL-dShippedRelease-88 DEPL-dShippedRelease-89 DEPL-dShippedRelease-90 DEPL-dShippedRelease-91 DEPL-dShippedRelease-92 DEPL-dShippedRelease-93 DEPL-dShippedRelease-94 DEPL-dShippedRelease-96 DEPL-dShippedRelease-97 DEPL-dShippedRelease-98 DEPL-dShippedRelease-99 DEPL-dShippedRelease-100 DEPL-dShippedRelease-101 DEPL-dShippedRelease-102 DEPL-dShippedRelease-103 DEPL-dShippedRelease-104 DEPL-dShippedRelease-105 DEPL-dShippedRelease-106 DEPL-dShippedRelease-108 DEPL-dShippedRelease-109 DEPL-dShippedRelease-110 DEPL-dShippedRelease-111 DEPL-dShippedRelease-112 DEPL-dShippedRelease-113 DEPL-dShippedRelease-114 DEPL-dShippedRelease-115 DEPL-dShippedRelease-116 DEPL-dShippedRelease-117 DEPL-dShippedRelease-118 DEPL-dShippedRelease-119 DEPL-dShippedRelease-120 DEPL-dShippedRelease-121 DEPL-dShippedRelease-122 DEPL-dShippedRelease-123 DEPL-dShippedRelease-124 DEPL-dShippedRelease-125 DEPL-dShippedRelease-126 DEPL-dShippedRelease-127 DEPL-dShippedRelease-128 DEPL-dShippedRelease-129 DEPL-dShippedRelease-130 DEPL-dShippedRelease-131 DEPL-dShippedRelease-132 DEPL-dShippedRelease-133 DEPL-dShippedRelease-134 DEPL-dShippedRelease-135 DEPL-dShippedRelease-136 DEPL-dShippedRelease-137 DEPL-dShippedRelease-138 DEPL-dShippedRelease-140 DEPL-dShippedRelease-141 DEPL-dShippedRelease-142 DEPL-dShippedRelease-143 DEPL-dShippedRelease-144 DEPL-dShippedRelease-145 |
| [2026-12-30-review-DEPL-dShippedRelease-1-closing-diff-review-area-b-round1.md](../reviews/2026-12-30-review-DEPL-dShippedRelease-1-closing-diff-review-area-b-round1.md) | diff-review | DEPL-dShippedRelease-1 DEPL-dShippedRelease-2 DEPL-dShippedRelease-3 DEPL-dShippedRelease-4 DEPL-dShippedRelease-5 DEPL-dShippedRelease-6 DEPL-dShippedRelease-7 DEPL-dShippedRelease-8 DEPL-dShippedRelease-9 DEPL-dShippedRelease-10 DEPL-dShippedRelease-11 DEPL-dShippedRelease-12 DEPL-dShippedRelease-13 DEPL-dShippedRelease-14 DEPL-dShippedRelease-15 DEPL-dShippedRelease-16 DEPL-dShippedRelease-17 DEPL-dShippedRelease-18 DEPL-dShippedRelease-19 DEPL-dShippedRelease-20 DEPL-dShippedRelease-21 DEPL-dShippedRelease-22 DEPL-dShippedRelease-23 DEPL-dShippedRelease-24 DEPL-dShippedRelease-25 DEPL-dShippedRelease-26 DEPL-dShippedRelease-27 DEPL-dShippedRelease-28 DEPL-dShippedRelease-29 DEPL-dShippedRelease-30 DEPL-dShippedRelease-31 DEPL-dShippedRelease-49 DEPL-dShippedRelease-50 DEPL-dShippedRelease-51 DEPL-dShippedRelease-52 DEPL-dShippedRelease-53 DEPL-dShippedRelease-54 DEPL-dShippedRelease-55 DEPL-dShippedRelease-56 DEPL-dShippedRelease-57 DEPL-dShippedRelease-58 DEPL-dShippedRelease-59 DEPL-dShippedRelease-60 DEPL-dShippedRelease-61 DEPL-dShippedRelease-62 DEPL-dShippedRelease-63 DEPL-dShippedRelease-64 DEPL-dShippedRelease-65 DEPL-dShippedRelease-66 DEPL-dShippedRelease-67 DEPL-dShippedRelease-68 DEPL-dShippedRelease-69 DEPL-dShippedRelease-70 DEPL-dShippedRelease-71 DEPL-dShippedRelease-72 DEPL-dShippedRelease-73 DEPL-dShippedRelease-74 DEPL-dShippedRelease-75 DEPL-dShippedRelease-76 DEPL-dShippedRelease-77 DEPL-dShippedRelease-78 DEPL-dShippedRelease-79 DEPL-dShippedRelease-80 DEPL-dShippedRelease-81 DEPL-dShippedRelease-82 DEPL-dShippedRelease-83 DEPL-dShippedRelease-84 DEPL-dShippedRelease-85 DEPL-dShippedRelease-86 DEPL-dShippedRelease-87 DEPL-dShippedRelease-88 DEPL-dShippedRelease-89 DEPL-dShippedRelease-90 DEPL-dShippedRelease-91 DEPL-dShippedRelease-92 DEPL-dShippedRelease-93 DEPL-dShippedRelease-94 DEPL-dShippedRelease-96 DEPL-dShippedRelease-97 DEPL-dShippedRelease-98 DEPL-dShippedRelease-99 DEPL-dShippedRelease-100 DEPL-dShippedRelease-101 DEPL-dShippedRelease-102 DEPL-dShippedRelease-103 DEPL-dShippedRelease-104 DEPL-dShippedRelease-105 DEPL-dShippedRelease-106 DEPL-dShippedRelease-108 DEPL-dShippedRelease-109 DEPL-dShippedRelease-110 DEPL-dShippedRelease-111 DEPL-dShippedRelease-112 DEPL-dShippedRelease-113 DEPL-dShippedRelease-114 DEPL-dShippedRelease-115 DEPL-dShippedRelease-116 DEPL-dShippedRelease-117 DEPL-dShippedRelease-118 DEPL-dShippedRelease-119 DEPL-dShippedRelease-120 DEPL-dShippedRelease-121 DEPL-dShippedRelease-122 DEPL-dShippedRelease-123 DEPL-dShippedRelease-124 DEPL-dShippedRelease-125 DEPL-dShippedRelease-126 DEPL-dShippedRelease-127 DEPL-dShippedRelease-128 DEPL-dShippedRelease-129 DEPL-dShippedRelease-130 DEPL-dShippedRelease-131 DEPL-dShippedRelease-132 DEPL-dShippedRelease-133 DEPL-dShippedRelease-134 DEPL-dShippedRelease-135 DEPL-dShippedRelease-136 DEPL-dShippedRelease-137 DEPL-dShippedRelease-138 DEPL-dShippedRelease-140 DEPL-dShippedRelease-141 DEPL-dShippedRelease-142 DEPL-dShippedRelease-143 DEPL-dShippedRelease-144 DEPL-dShippedRelease-145 |
| [2026-12-30-review-DEPL-dShippedRelease-1-closing-diff-review-area-c-round1.md](../reviews/2026-12-30-review-DEPL-dShippedRelease-1-closing-diff-review-area-c-round1.md) | diff-review | DEPL-dShippedRelease-1 DEPL-dShippedRelease-2 DEPL-dShippedRelease-3 DEPL-dShippedRelease-4 DEPL-dShippedRelease-5 DEPL-dShippedRelease-6 DEPL-dShippedRelease-7 DEPL-dShippedRelease-8 DEPL-dShippedRelease-9 DEPL-dShippedRelease-10 DEPL-dShippedRelease-11 DEPL-dShippedRelease-12 DEPL-dShippedRelease-13 DEPL-dShippedRelease-14 DEPL-dShippedRelease-15 DEPL-dShippedRelease-16 DEPL-dShippedRelease-17 DEPL-dShippedRelease-18 DEPL-dShippedRelease-19 DEPL-dShippedRelease-20 DEPL-dShippedRelease-21 DEPL-dShippedRelease-22 DEPL-dShippedRelease-23 DEPL-dShippedRelease-24 DEPL-dShippedRelease-25 DEPL-dShippedRelease-26 DEPL-dShippedRelease-27 DEPL-dShippedRelease-28 DEPL-dShippedRelease-29 DEPL-dShippedRelease-30 DEPL-dShippedRelease-31 DEPL-dShippedRelease-49 DEPL-dShippedRelease-50 DEPL-dShippedRelease-51 DEPL-dShippedRelease-52 DEPL-dShippedRelease-53 DEPL-dShippedRelease-54 DEPL-dShippedRelease-55 DEPL-dShippedRelease-56 DEPL-dShippedRelease-57 DEPL-dShippedRelease-58 DEPL-dShippedRelease-59 DEPL-dShippedRelease-60 DEPL-dShippedRelease-61 DEPL-dShippedRelease-62 DEPL-dShippedRelease-63 DEPL-dShippedRelease-64 DEPL-dShippedRelease-65 DEPL-dShippedRelease-66 DEPL-dShippedRelease-67 DEPL-dShippedRelease-68 DEPL-dShippedRelease-69 DEPL-dShippedRelease-70 DEPL-dShippedRelease-71 DEPL-dShippedRelease-72 DEPL-dShippedRelease-73 DEPL-dShippedRelease-74 DEPL-dShippedRelease-75 DEPL-dShippedRelease-76 DEPL-dShippedRelease-77 DEPL-dShippedRelease-78 DEPL-dShippedRelease-79 DEPL-dShippedRelease-80 DEPL-dShippedRelease-81 DEPL-dShippedRelease-82 DEPL-dShippedRelease-83 DEPL-dShippedRelease-84 DEPL-dShippedRelease-85 DEPL-dShippedRelease-86 DEPL-dShippedRelease-87 DEPL-dShippedRelease-88 DEPL-dShippedRelease-89 DEPL-dShippedRelease-90 DEPL-dShippedRelease-91 DEPL-dShippedRelease-92 DEPL-dShippedRelease-93 DEPL-dShippedRelease-94 DEPL-dShippedRelease-96 DEPL-dShippedRelease-97 DEPL-dShippedRelease-98 DEPL-dShippedRelease-99 DEPL-dShippedRelease-100 DEPL-dShippedRelease-101 DEPL-dShippedRelease-102 DEPL-dShippedRelease-103 DEPL-dShippedRelease-104 DEPL-dShippedRelease-105 DEPL-dShippedRelease-106 DEPL-dShippedRelease-108 DEPL-dShippedRelease-109 DEPL-dShippedRelease-110 DEPL-dShippedRelease-111 DEPL-dShippedRelease-112 DEPL-dShippedRelease-113 DEPL-dShippedRelease-114 DEPL-dShippedRelease-115 DEPL-dShippedRelease-116 DEPL-dShippedRelease-117 DEPL-dShippedRelease-118 DEPL-dShippedRelease-119 DEPL-dShippedRelease-120 DEPL-dShippedRelease-121 DEPL-dShippedRelease-122 DEPL-dShippedRelease-123 DEPL-dShippedRelease-124 DEPL-dShippedRelease-125 DEPL-dShippedRelease-126 DEPL-dShippedRelease-127 DEPL-dShippedRelease-128 DEPL-dShippedRelease-129 DEPL-dShippedRelease-130 DEPL-dShippedRelease-131 DEPL-dShippedRelease-132 DEPL-dShippedRelease-133 DEPL-dShippedRelease-134 DEPL-dShippedRelease-135 DEPL-dShippedRelease-136 DEPL-dShippedRelease-137 DEPL-dShippedRelease-138 DEPL-dShippedRelease-140 DEPL-dShippedRelease-141 DEPL-dShippedRelease-142 DEPL-dShippedRelease-143 DEPL-dShippedRelease-144 DEPL-dShippedRelease-145 |

<!-- /gen:spec-records -->

## 1. Goal

Close finding id 96 of `reviews/2026-10-30-review-DEPL-dShippedRelease-49-spec-audit-round1.md`, HIGH, which shares item H6 with id 8 (DEPL-dShippedRelease-94). Unit
69 S3 accepts only a released build lease, so `check_unleased` goes false the moment the build run
re-leases the slug, and its unit leases and mail refs then fail the term too. A spec run's close is held
on the safety paths unit 68 exists to fix until the build run tombstones. This unit records the
hand-over, so the term asks whether it happened and not what the lease reads now.

## 2. Scope (IN)

- **S1** — The field. `LANDING_FIELDS` gains `handover-epoch`, written `-` by `--deploy record`, settable
  by `set_landing_field`, and the `landing` row of `tools/memory-tree/record-kinds.toml` gains it in the same
  pass, since `tools/memory-tree/record_kinds.py#check_row` reds a row whose `fields` and `source` differ. `run_unlease --as landed` on a true `test_carry_forward_landing` writes the
  hand-over's epoch to it as its last step, after unit 4 S8's mailbox and unit leases. The release that hands
  the build lease over ends its record on the line `handover: <landed sha>`, and `read_handover_epoch`, the
  verb `deploy_items.py handover-epoch --slug <slug> --sha <sha>`, finds the epoch of that hand-over in the
  lease's own history by that line, whoever holds the lease since. `run_unlease` asks it before any write and
  again after the release, then writes the field, so a walk killed between the release and the write is
  finished by the next one with the epoch of its own hand-over. It prints `already handed over`, exit 0, only
  where that history names this landing. A lease released any other way names no landing, so it is refused,
  exit 2, on a line that says to take it first with `--lease acquire build <slug>`. Observed by AC2.
- **S2** — The read, narrowed to a caller. `read_lease_epoch(slug, root)` in `tools/loop/deploy_items.py` runs
  the landed `unattended.sh --lease status build <slug>`
  (`tools/unattended/unattended.sh#print_lease_status`), one bounded read of the remote, and answers the sixth
  TAB field, the `epoch`. Its `lease — none · <tail>` line is no epoch. A read is dead on its exit 2, and on a
  sixth field that is no positive decimal integer, since the verb prints a malformed record's `epoch` as it
  stands and exits 0. Observed by AC1, AC3.
- **S3** — The term. `check_unleased` on a true test passes when the field is not `-` and S2 is at or
  above it, reading no unit lease and no mail ref, which are the next run's. S2's dead read holds,
  printing `dead probe`. Every other case stands as unit 4 S11 says, except that a unit lease which reads
  `released` under a terminal build lease holds nothing: nobody holds it, and no act would ever end it
  (DEPL-dShippedRelease-161). One that is live, held or stale still holds the close. The notice asks the
  lease's history as S1 does: `test_lease_ended`, which `run_deploy_notify` alone still calls, reads the
  mailbox as closed where the build lease is terminal or its history names this landing's hand-over, whoever
  holds the lease now, so a walk run again beside the next run posts nothing into that run's mailbox.
  Observed by AC1, AC3.
- **S4** — The landing a close names (DEPL-dShippedRelease-159). The closing line of `--close` and the Land
  section of the unattended Skill name `--deploy land <slug>`, which takes the build's turn in the landing
  queue, where `RUN_CLAIMS` is on and the loop kit resolves, and the plain lander elsewhere.
  NOT OBSERVED by a criterion of §6: a check in the case `engine-two-runs-late-close` and a row of
  `tools/unattended/unattended.test.sh` observe the closing line.
- **S5** — The parameter's name (DEPL-dShippedRelease-164). `tools/loop/breakpoints.py#read_breakpoints` takes
  its commit as `at`, the name `read_tag_policy` has, at the function and its caller, so `rev` is free there.
  NOT OBSERVED by a criterion of §6: it is a rename that changes no behaviour.

## 3. Non-goals (OUT)

- The late route: DEPL-dShippedRelease-94, the other half of item H6.
- The closing landing's tombstone: unit 69 S4 stands.
- A reading of a lease's history for a bare `released` record: §4's alternative. S1 reads it for the line that
  names this landing and for nothing else.

### Edges

- **consumes-from** `DEPL-dShippedRelease-94` — the late route, past which this unit's close term finishes
- **consumes-from** `DEPL-dShippedRelease-69` — S2's hand-over and S3's term, which this unit supersedes
- **consumes-from** `DEPL-dShippedRelease-4` — `run_unlease`'s order and `check_unleased`
- **consumes-from** `DEPL-dShippedRelease-1` — `LANDING_FIELDS` and the settable set
- **consumes-from** external — TOOL-dPlacedRequest-16's hand-over and TOOL-dPlacedRequest-34 S22's `--lease status`, each landed at `04fefcde5c`
- **hands-off** `DEPL-dShippedRelease-123` — S1 and S3, which this unit supersedes, and `read_lease_epoch` (round-3 id 59)
- **hands-off** `DEPL-dShippedRelease-125` — the text and code which the round-3 minors batch repairs (round-3 ids 7, 8, 31, 32, 60)
- **hands-off** `DEPL-dShippedRelease-138` — `read_lease_epoch`, which the batch repairs (round-4 ids 7, 37)

## 4. Design

### Evidence

- TOOL-dPlacedRequest-16 S1: a `released` record is taken "at its epoch plus one", and S5 holds the epoch rising for the lease's whole life, so an epoch at or above the hand-over's is a state at or after it. Landed so: `tools/unattended/unattended.sh#check_claim_writable` hands a `released` record to any taker, its own releaser included, at the epoch plus one, and a release keeps its holder's epoch.
- `--claims` prints fields 1 to 5 and no epoch; `--lease status` prints the epoch as its sixth, so S2 parses no ref. The claim read marks a record whose `epoch` is not `[1-9][0-9]*` as `unknown` and keeps its bytes, and the verb prints them.
- Unit 4 S8 closes the mailbox before the lease write and S11's term reads every unit lease and `refs/gov/mail/<slug>/`, which a build run re-populates.

### Supersedes

- Unit 69 S3's "accepts a released build lease".
- Unit 69 S2's `already handed over`, which the closer printed over any released lease of a carry-forward
  landing with no mail left: S1 says it only where the lease's history names this landing.
- Unit 69 S2's rule for the notice, which read the mailbox as closed where the build lease reads terminal or
  released: S3's reading of the lease's history.
- Unit 1 §4 "Data model": one line, `handover-epoch: - | <n>`, after `carries`; S6's settable list gains the key.
- Unit 4 S11's term for a true test, and on any landing its hold on a unit lease that reads `released` under a
  terminal build lease.

### Inventory

| Minted | Kind | Naming cell |
|---|---|---|
| `read_lease_epoch` | function, `tools/loop/deploy_items.py` | `py.function`, OK by `--suggest` at writing |
| `handover-epoch` | landing record field | none |
| `read_handover_epoch`, `print_handover_epoch` | functions, `tools/loop/deploy_items.py` | `py.function`, each OK by `--suggest` at `f7a09af21d` |
| `handover-epoch` | a verb of `tools/loop/deploy_items.py`, which the driver asks | none |
| `handover: <landed sha>` | the line that ends a hand-over's lease record | none |
| `read_handover_epoch`, `write_handover_epoch`, `render_land_command` | shell functions, `tools/unattended/unattended.sh` | `sh.function`, each OK by `--suggest` at `f7a09af21d` |

### Migration

None. The record is new in this build, so no landed record lacks the field.

### Files touched (estimate)

- `tools/loop/deploy_items.py`: S1, S2, S3
- `tools/unattended/unattended.sh`: S1, `run_unlease`; S4, `render_land_command`
- `tools/unattended/unattended.test.sh`: a row for each new exit of the driver
- `tools/memory-tree/record-kinds.toml`: S1's field on the `landing` row
- `tools/loop/deploy_fixture.py`: the case of §6
- `tools/loop/breakpoints.py`: S5
- `tools/loop/README.md`: the field, the term and the hand-over's line
- `tools/unattended/SKILL.template.md`, rendered to `.claude/skills/unattended/SKILL.md`: S4's Land section
- `tools/unattended/VERBS.template.md`, rendered to `memory/guides/UNATTENDED-VERBS.md`: what `--deploy unlease` and `--deploy close` do and print
- `tools/unattended/STOPS.template.md`, rendered to `memory/guides/UNATTENDED-STOPS.md`: what ends a build lease
- `help/deploy.md`: the field, the hand-over and the close that comes after it

### Alternatives rejected

- **Reading `--claims` for a holder other than this run.** A stale take-over of this same landing reads the same, so the term would pass while a second node is mid-walk.
- **Walking the lease ref's chain for a bare `released` record.** It finds an earlier landing's hand-over on a slug that landed twice. S1's record names its landing, so the chain is read for that line alone, and the close asks the field.

## 5. Production-readiness checklist

- security — N/A — no new write path, stored-content class, outbound call or automation surface.
- perf / scale — N/A — a read or a compare on a path that already runs once per landing.
- error / empty / loading states — S3 names the dead probe, and AC3 plants it. S1 refuses a lease released by hand, naming the act that takes it back.
- observability — the term prints `check_unleased — carried · epoch <n> ≥ <hand-over>` on a pass.
- risks — a wrong reading of the stated repair reds at its own fixture. S4 and S5 ride with it: S4 has a check of its own, and S5 is a rename that changes no behaviour.
- testing — the criteria of §6 and the arms of §7.
- migration — N/A — the record is new in this build, so no landed record lacks the field.
- user docs — `help/deploy.md` states the field, what `unlease` writes and prints, a lease released by hand among it, and that `close` passes whether or not the next run holds the lease. `tools/loop/README.md`, the verbs and stops guides and the Skill, which render from their templates, state the same rules.

## 6. Acceptance criteria

- **AC1** — When `python deploy_fixture.py --case engine-two-runs-late-close` lands a spec run with a
  red core and its build run live, with a live unit lease and a mail ref of its own, the copy lands and
  `deploy.close` records row T3 of the build table in `tools/loop/loop.toml`, `deploying` to `landed`.
  Red when: the close of a spec run holds on leases of the next run.
- **AC2** — When the case's `read-landing` runs after `deploy.unlease`, it prints
  `handover-epoch<TAB><n>`, and `-` on a landing that tombstoned.
  Red when: a closing landing reads as a hand-over, or a hand-over leaves no witness.
- **AC3** — When `--case engine-unleased-dead-probe` kills the remote, `--deploy close` exits 3 printing
  `dead probe`, and so it does over a live remote whose lease record holds an `epoch` that is no positive
  integer.
  Red when: a network fault or a malformed record passes the term.

## 7. Gates

`unattended kit gate` · `spec tokens (a spec's own names resolve)` · `memory hygiene` · `driver populations (verbs rowed, free-text verbs driven, conf keys defaulted)` · `scratch-guard self-test` · `tier2-review self-test` · `integrations release` · `check-wiring self-test` · `lexicon naming predicates` · `recall floor` · `recall floor arms`

New arm: tools/loop/deploy_fixture.py · covers AC1 AC2 AC3 · `engine-two-runs-late-close`, its failing case a released lease read alone · none

New arm: tools/unattended/unattended.test.sh · covers none · a row for each new exit of the driver and one for the landing a close names, its failing case a crash of the `handover-epoch` reader taken for a landing that handed nothing over · none

## 8. Open questions

- **F1 — What proves the hand-over happened?** Options: (a) a landing-record field, the epoch; (b) the
  holder in `--claims`; (c) the lease chain, read for a bare `released` record. (b) cannot tell a take-over from the
  next run, and (c) reads an earlier landing's hand-over. RESOLVED (agent, 2026-11-01, delegated): (a), rung 3, a witness
  of this landing alone. widens: none · relaxes: none
  As built, (a) stands as what the close asks, and S1's line `handover: <landed sha>` in the lease's own record,
  which (c) as put here did not have, is how a later walk finds the epoch to write.

## 9. Revision log

- rev-1 · 2026-11-01 · initial draft, promoted from review id 96 (HIGH, item H6) of the round-2 spec audit.
- rev-2 · 2026-11-01 · §3 · the Edges gain the mirror of each edge the round-3 spec audit's promoted units declare toward this unit (units 123, 125); no scope, design or criterion moved.
- rev-3 · 2026-11-01 · §3 · the Edges gain the mirror of each edge the round-4 spec audit's promoted units declare toward this unit (units 138); no scope, design or criterion moved.
- rev-4 · 2026-12-03 · §7 · the leg line gains `driver populations (verbs rowed, free-text verbs driven, conf keys defaulted)`, `scratch-guard self-test` and `tier2-review self-test`, whose guards Files touched's `tools/unattended/unattended.sh` trips, as the spec-token checker named it at 7c685cecc, by the brief 2026-12-03-prompt-DEPL-dShippedRelease-1-spec-tokens-brief; nothing else moved.
- rev-5 · 2026-12-26 · §2, §3, §4, §6 AC1, §10 · re-grounded on HEAD `04fefcde5c`: the landed `--lease status` prints a lease's epoch, so S2 narrows to calling it, S1's field joins the record-kind row its gate compares, the hand-over rule is cited as landed, and the close move is row T3, the table holding no T10, by the brief 2026-12-26-prompt-DEPL-dShippedRelease-1-reground-brief. Correction pass, the same day, §2 S2 and S3, §4, §6 AC3: the landed verb exits 0 over a malformed record and prints its epoch as it stands, so S2 reads a sixth field that is no positive integer as dead, as DEPL-dShippedRelease-125 S26 states.
- rev-6 · 2026-12-27 · §7 · the leg line gains `integrations release`, whose guards Files touched trips since DEPL-dShippedRelease-15's kit, as the spec-token checker named it at 25a6a4b691, by the brief 2026-12-27-prompt-DEPL-dShippedRelease-94-spec-legs-brief; nothing else moved.
- rev-7 · 2026-12-28 · §2 S1, S3, S4 and S5, §3, §4 Supersedes, Inventory, Files touched and the rejected alternative, §5, §7, §8 F1, §10 · the built unit's deviation records folded, each checked against the pass commit `f7a09af21d`: 2026-12-28-build-DEPL-dShippedRelease-95-deviation-950 (the release's own record names the landing it handed over, and the epoch is found by that line), 2026-12-28-build-DEPL-dShippedRelease-95-deviation-951 (a lease released by hand is no hand-over and is refused), 2026-12-28-build-DEPL-dShippedRelease-95-deviation-952 (a unit lease that reads `released` under a terminal build lease holds no close), 2026-12-28-build-DEPL-dShippedRelease-95-deviation-953 (the notice asks the lease's history whether the mailbox is closed) and 2026-12-28-build-DEPL-dShippedRelease-95-deviation-954 (DEPL-dShippedRelease-159 and DEPL-dShippedRelease-164 join the scope as S4 and S5, with the suite rows, the guides, the README and the help page, whose paths trip the legs the leg line gains). No status, and no criterion's label or text, moved.

## 10. Reuse audit

The seam extended is `check_unleased` and `run_unlease` (unit 4 S8, S11, unit 69 S3), the record's field set (unit 1
S1), and for the epoch the landed `tools/unattended/unattended.sh#print_lease_status`, which S2 calls. The scout's
record, `2026-10-30-build-DEPL-dShippedRelease-1-reuse-scout-a.md`, names the closer and no reader of a hand-over's
epoch, and no existing seam holds a witness of one landing's hand-over, which S1 adds on the lease's own
record and on the landing record. The
recall probe surfaced unit 69 and report item H6, which agree with this reading.

Recall terms used:
`python tools/memory-recall/query.py "how does a carry-forward landing close late after the build run leases the slug" --terms "records-after-close late landing carry-forward lease released build run tombstone fence check_unleased"`
