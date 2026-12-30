# DEPL-dShippedRelease-69 — a landing that closes by carry-forward hands its lease back, so a second run of one slug can acquire it

**Status:** CLOSED · rev-7 · 2026-12-27 · node d · Tier-2 · base 04fefcde · streams deployer · order 11 · advances DEPL-dShippedRelease-32 · closes DEPL-dShippedRelease-46 DEPL-dShippedRelease-47

**Derived:** PLAY-dClosedLoop-2

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-10-30-build-DEPL-dShippedRelease-1-agent-ledger.md](../build/2026-10-30-build-DEPL-dShippedRelease-1-agent-ledger.md) | log | DEPL-dShippedRelease-1 DEPL-dShippedRelease-2 DEPL-dShippedRelease-3 DEPL-dShippedRelease-4 DEPL-dShippedRelease-5 DEPL-dShippedRelease-6 DEPL-dShippedRelease-7 DEPL-dShippedRelease-8 DEPL-dShippedRelease-9 DEPL-dShippedRelease-10 DEPL-dShippedRelease-11 DEPL-dShippedRelease-12 DEPL-dShippedRelease-13 DEPL-dShippedRelease-14 DEPL-dShippedRelease-15 DEPL-dShippedRelease-16 DEPL-dShippedRelease-17 DEPL-dShippedRelease-18 DEPL-dShippedRelease-19 DEPL-dShippedRelease-20 DEPL-dShippedRelease-21 DEPL-dShippedRelease-22 DEPL-dShippedRelease-23 DEPL-dShippedRelease-24 DEPL-dShippedRelease-25 DEPL-dShippedRelease-26 DEPL-dShippedRelease-27 DEPL-dShippedRelease-28 DEPL-dShippedRelease-29 DEPL-dShippedRelease-30 DEPL-dShippedRelease-31 DEPL-dShippedRelease-49 DEPL-dShippedRelease-50 DEPL-dShippedRelease-51 DEPL-dShippedRelease-52 DEPL-dShippedRelease-53 DEPL-dShippedRelease-54 DEPL-dShippedRelease-55 DEPL-dShippedRelease-56 DEPL-dShippedRelease-57 DEPL-dShippedRelease-58 DEPL-dShippedRelease-59 DEPL-dShippedRelease-60 DEPL-dShippedRelease-61 DEPL-dShippedRelease-62 DEPL-dShippedRelease-63 DEPL-dShippedRelease-64 DEPL-dShippedRelease-65 DEPL-dShippedRelease-66 DEPL-dShippedRelease-67 DEPL-dShippedRelease-68 DEPL-dShippedRelease-70 DEPL-dShippedRelease-71 DEPL-dShippedRelease-72 DEPL-dShippedRelease-73 DEPL-dShippedRelease-74 DEPL-dShippedRelease-75 DEPL-dShippedRelease-76 DEPL-dShippedRelease-77 DEPL-dShippedRelease-78 DEPL-dShippedRelease-79 DEPL-dShippedRelease-80 DEPL-dShippedRelease-81 DEPL-dShippedRelease-82 DEPL-dShippedRelease-83 DEPL-dShippedRelease-84 DEPL-dShippedRelease-85 DEPL-dShippedRelease-86 DEPL-dShippedRelease-87 DEPL-dShippedRelease-88 DEPL-dShippedRelease-89 DEPL-dShippedRelease-90 DEPL-dShippedRelease-91 DEPL-dShippedRelease-92 DEPL-dShippedRelease-93 DEPL-dShippedRelease-94 DEPL-dShippedRelease-95 DEPL-dShippedRelease-96 DEPL-dShippedRelease-97 DEPL-dShippedRelease-98 DEPL-dShippedRelease-99 DEPL-dShippedRelease-100 DEPL-dShippedRelease-101 DEPL-dShippedRelease-102 DEPL-dShippedRelease-103 DEPL-dShippedRelease-104 DEPL-dShippedRelease-105 DEPL-dShippedRelease-106 DEPL-dShippedRelease-108 DEPL-dShippedRelease-109 DEPL-dShippedRelease-110 DEPL-dShippedRelease-111 DEPL-dShippedRelease-112 DEPL-dShippedRelease-113 DEPL-dShippedRelease-114 DEPL-dShippedRelease-115 DEPL-dShippedRelease-116 DEPL-dShippedRelease-117 DEPL-dShippedRelease-118 DEPL-dShippedRelease-119 DEPL-dShippedRelease-120 DEPL-dShippedRelease-121 DEPL-dShippedRelease-122 DEPL-dShippedRelease-123 DEPL-dShippedRelease-124 DEPL-dShippedRelease-125 DEPL-dShippedRelease-126 DEPL-dShippedRelease-127 DEPL-dShippedRelease-128 DEPL-dShippedRelease-129 DEPL-dShippedRelease-130 DEPL-dShippedRelease-131 DEPL-dShippedRelease-132 DEPL-dShippedRelease-133 DEPL-dShippedRelease-134 DEPL-dShippedRelease-135 DEPL-dShippedRelease-136 DEPL-dShippedRelease-137 DEPL-dShippedRelease-138 DEPL-dShippedRelease-140 DEPL-dShippedRelease-141 DEPL-dShippedRelease-142 DEPL-dShippedRelease-143 DEPL-dShippedRelease-144 DEPL-dShippedRelease-145 DEPL-dShippedRelease-178 DEPL-dShippedRelease-179 |
| [2026-12-26-build-DEPL-dShippedRelease-1-role-metrics.tsv](../build/2026-12-26-build-DEPL-dShippedRelease-1-role-metrics.tsv) | log | DEPL-dShippedRelease-1 DEPL-dShippedRelease-2 DEPL-dShippedRelease-3 DEPL-dShippedRelease-4 DEPL-dShippedRelease-5 DEPL-dShippedRelease-6 DEPL-dShippedRelease-7 DEPL-dShippedRelease-8 DEPL-dShippedRelease-9 DEPL-dShippedRelease-10 DEPL-dShippedRelease-11 DEPL-dShippedRelease-12 DEPL-dShippedRelease-13 DEPL-dShippedRelease-14 DEPL-dShippedRelease-15 DEPL-dShippedRelease-16 DEPL-dShippedRelease-17 DEPL-dShippedRelease-18 DEPL-dShippedRelease-19 DEPL-dShippedRelease-20 DEPL-dShippedRelease-21 DEPL-dShippedRelease-22 DEPL-dShippedRelease-23 DEPL-dShippedRelease-24 DEPL-dShippedRelease-25 DEPL-dShippedRelease-26 DEPL-dShippedRelease-27 DEPL-dShippedRelease-28 DEPL-dShippedRelease-29 DEPL-dShippedRelease-30 DEPL-dShippedRelease-31 DEPL-dShippedRelease-49 DEPL-dShippedRelease-50 DEPL-dShippedRelease-51 DEPL-dShippedRelease-52 DEPL-dShippedRelease-53 DEPL-dShippedRelease-54 DEPL-dShippedRelease-55 DEPL-dShippedRelease-56 DEPL-dShippedRelease-57 DEPL-dShippedRelease-58 DEPL-dShippedRelease-59 DEPL-dShippedRelease-60 DEPL-dShippedRelease-61 DEPL-dShippedRelease-62 DEPL-dShippedRelease-63 DEPL-dShippedRelease-64 DEPL-dShippedRelease-65 DEPL-dShippedRelease-66 DEPL-dShippedRelease-67 DEPL-dShippedRelease-68 DEPL-dShippedRelease-70 DEPL-dShippedRelease-71 DEPL-dShippedRelease-72 DEPL-dShippedRelease-73 DEPL-dShippedRelease-74 DEPL-dShippedRelease-75 DEPL-dShippedRelease-76 DEPL-dShippedRelease-77 DEPL-dShippedRelease-78 DEPL-dShippedRelease-79 DEPL-dShippedRelease-80 DEPL-dShippedRelease-81 DEPL-dShippedRelease-82 DEPL-dShippedRelease-83 DEPL-dShippedRelease-84 DEPL-dShippedRelease-85 DEPL-dShippedRelease-86 DEPL-dShippedRelease-87 DEPL-dShippedRelease-88 DEPL-dShippedRelease-89 DEPL-dShippedRelease-90 DEPL-dShippedRelease-91 DEPL-dShippedRelease-92 DEPL-dShippedRelease-93 DEPL-dShippedRelease-94 DEPL-dShippedRelease-95 DEPL-dShippedRelease-96 DEPL-dShippedRelease-97 DEPL-dShippedRelease-98 DEPL-dShippedRelease-99 DEPL-dShippedRelease-100 DEPL-dShippedRelease-101 DEPL-dShippedRelease-102 DEPL-dShippedRelease-103 DEPL-dShippedRelease-104 DEPL-dShippedRelease-105 DEPL-dShippedRelease-106 DEPL-dShippedRelease-108 DEPL-dShippedRelease-109 DEPL-dShippedRelease-110 DEPL-dShippedRelease-111 DEPL-dShippedRelease-112 DEPL-dShippedRelease-113 DEPL-dShippedRelease-114 DEPL-dShippedRelease-115 DEPL-dShippedRelease-116 DEPL-dShippedRelease-117 DEPL-dShippedRelease-118 DEPL-dShippedRelease-119 DEPL-dShippedRelease-120 DEPL-dShippedRelease-121 DEPL-dShippedRelease-122 DEPL-dShippedRelease-123 DEPL-dShippedRelease-124 DEPL-dShippedRelease-125 DEPL-dShippedRelease-126 DEPL-dShippedRelease-127 DEPL-dShippedRelease-128 DEPL-dShippedRelease-129 DEPL-dShippedRelease-130 DEPL-dShippedRelease-131 DEPL-dShippedRelease-132 DEPL-dShippedRelease-133 DEPL-dShippedRelease-134 DEPL-dShippedRelease-135 DEPL-dShippedRelease-136 DEPL-dShippedRelease-137 DEPL-dShippedRelease-138 DEPL-dShippedRelease-140 DEPL-dShippedRelease-141 DEPL-dShippedRelease-142 DEPL-dShippedRelease-143 DEPL-dShippedRelease-144 DEPL-dShippedRelease-145 DEPL-dShippedRelease-178 DEPL-dShippedRelease-179 |
| [2026-12-27-build-DEPL-dShippedRelease-69-1-acceptance-ledger.md](../build/2026-12-27-build-DEPL-dShippedRelease-69-1-acceptance-ledger.md) | log | — |
| [2026-12-27-build-DEPL-dShippedRelease-69-deviation-907.md](../build/2026-12-27-build-DEPL-dShippedRelease-69-deviation-907.md) | deviation | — |
| [2026-12-27-build-DEPL-dShippedRelease-69-deviation-908.md](../build/2026-12-27-build-DEPL-dShippedRelease-69-deviation-908.md) | deviation | — |
| [2026-12-27-build-DEPL-dShippedRelease-69-deviation-909.md](../build/2026-12-27-build-DEPL-dShippedRelease-69-deviation-909.md) | deviation | — |
| [2026-12-27-build-DEPL-dShippedRelease-69-deviation-910.md](../build/2026-12-27-build-DEPL-dShippedRelease-69-deviation-910.md) | deviation | — |
| [2026-12-27-build-DEPL-dShippedRelease-69-deviation-911.md](../build/2026-12-27-build-DEPL-dShippedRelease-69-deviation-911.md) | deviation | — |
| [2026-12-27-build-DEPL-dShippedRelease-69-deviation-912.md](../build/2026-12-27-build-DEPL-dShippedRelease-69-deviation-912.md) | deviation | — |
| [2026-12-27-build-DEPL-dShippedRelease-69-widen-29.md](../build/2026-12-27-build-DEPL-dShippedRelease-69-widen-29.md) | widen | — |
| [2026-12-30-build-DEPL-dShippedRelease-1-seen-red.md](../build/2026-12-30-build-DEPL-dShippedRelease-1-seen-red.md) | journal | DEPL-dShippedRelease-1 DEPL-dShippedRelease-3 DEPL-dShippedRelease-4 DEPL-dShippedRelease-6 DEPL-dShippedRelease-7 DEPL-dShippedRelease-8 DEPL-dShippedRelease-9 DEPL-dShippedRelease-10 DEPL-dShippedRelease-11 DEPL-dShippedRelease-15 DEPL-dShippedRelease-16 DEPL-dShippedRelease-17 DEPL-dShippedRelease-19 DEPL-dShippedRelease-20 DEPL-dShippedRelease-21 DEPL-dShippedRelease-22 DEPL-dShippedRelease-23 DEPL-dShippedRelease-24 DEPL-dShippedRelease-26 DEPL-dShippedRelease-27 DEPL-dShippedRelease-31 DEPL-dShippedRelease-66 DEPL-dShippedRelease-102 DEPL-dShippedRelease-122 DEPL-dShippedRelease-125 DEPL-dShippedRelease-126 DEPL-dShippedRelease-128 DEPL-dShippedRelease-143 DEPL-dShippedRelease-179 |
| [2026-11-03-prompt-DEPL-dShippedRelease-1-parents-crosscheck.md](../prompts/2026-11-03-prompt-DEPL-dShippedRelease-1-parents-crosscheck.md) | research | DEPL-dShippedRelease-1 DEPL-dShippedRelease-4 DEPL-dShippedRelease-5 DEPL-dShippedRelease-6 DEPL-dShippedRelease-11 DEPL-dShippedRelease-12 DEPL-dShippedRelease-15 DEPL-dShippedRelease-30 DEPL-dShippedRelease-58 DEPL-dShippedRelease-68 DEPL-dShippedRelease-78 DEPL-dShippedRelease-94 DEPL-dShippedRelease-95 DEPL-dShippedRelease-123 DEPL-dShippedRelease-125 DEPL-dShippedRelease-129 DEPL-dShippedRelease-138 DEPL-dShippedRelease-144 |
| [2026-12-27-prompt-DEPL-dShippedRelease-69-1-prompt-writer.md](../prompts/2026-12-27-prompt-DEPL-dShippedRelease-69-1-prompt-writer.md) | log | — |
| [2026-12-27-prompt-DEPL-dShippedRelease-69-2-spec-writer.md](../prompts/2026-12-27-prompt-DEPL-dShippedRelease-69-2-spec-writer.md) | log | — |
| [2026-12-27-prompt-DEPL-dShippedRelease-69-build-brief.md](../prompts/2026-12-27-prompt-DEPL-dShippedRelease-69-build-brief.md) | research | — |
| [2026-12-27-prompt-DEPL-dShippedRelease-69-fold.md](../prompts/2026-12-27-prompt-DEPL-dShippedRelease-69-fold.md) | research | — |
| [2026-10-30-review-DEPL-dShippedRelease-49-spec-audit-round1.md](../reviews/2026-10-30-review-DEPL-dShippedRelease-49-spec-audit-round1.md) | spec-audit | DEPL-dShippedRelease-65 DEPL-dShippedRelease-66 DEPL-dShippedRelease-49 DEPL-dShippedRelease-50 DEPL-dShippedRelease-70 DEPL-dShippedRelease-71 DEPL-dShippedRelease-72 DEPL-dShippedRelease-53 DEPL-dShippedRelease-56 DEPL-dShippedRelease-58 DEPL-dShippedRelease-59 DEPL-dShippedRelease-68 DEPL-dShippedRelease-51 DEPL-dShippedRelease-52 DEPL-dShippedRelease-60 DEPL-dShippedRelease-73 DEPL-dShippedRelease-55 DEPL-dShippedRelease-77 DEPL-dShippedRelease-61 DEPL-dShippedRelease-62 DEPL-dShippedRelease-63 DEPL-dShippedRelease-64 DEPL-dShippedRelease-76 DEPL-dShippedRelease-75 DEPL-dShippedRelease-67 DEPL-dShippedRelease-54 DEPL-dShippedRelease-57 DEPL-dShippedRelease-74 DEPL-dShippedRelease-78 |
| [2026-12-30-review-DEPL-dShippedRelease-1-closing-diff-review-area-a-round1.md](../reviews/2026-12-30-review-DEPL-dShippedRelease-1-closing-diff-review-area-a-round1.md) | diff-review | DEPL-dShippedRelease-1 DEPL-dShippedRelease-2 DEPL-dShippedRelease-3 DEPL-dShippedRelease-4 DEPL-dShippedRelease-5 DEPL-dShippedRelease-6 DEPL-dShippedRelease-7 DEPL-dShippedRelease-8 DEPL-dShippedRelease-9 DEPL-dShippedRelease-10 DEPL-dShippedRelease-11 DEPL-dShippedRelease-12 DEPL-dShippedRelease-13 DEPL-dShippedRelease-14 DEPL-dShippedRelease-15 DEPL-dShippedRelease-16 DEPL-dShippedRelease-17 DEPL-dShippedRelease-18 DEPL-dShippedRelease-19 DEPL-dShippedRelease-20 DEPL-dShippedRelease-21 DEPL-dShippedRelease-22 DEPL-dShippedRelease-23 DEPL-dShippedRelease-24 DEPL-dShippedRelease-25 DEPL-dShippedRelease-26 DEPL-dShippedRelease-27 DEPL-dShippedRelease-28 DEPL-dShippedRelease-29 DEPL-dShippedRelease-30 DEPL-dShippedRelease-31 DEPL-dShippedRelease-49 DEPL-dShippedRelease-50 DEPL-dShippedRelease-51 DEPL-dShippedRelease-52 DEPL-dShippedRelease-53 DEPL-dShippedRelease-54 DEPL-dShippedRelease-55 DEPL-dShippedRelease-56 DEPL-dShippedRelease-57 DEPL-dShippedRelease-58 DEPL-dShippedRelease-59 DEPL-dShippedRelease-60 DEPL-dShippedRelease-61 DEPL-dShippedRelease-62 DEPL-dShippedRelease-63 DEPL-dShippedRelease-64 DEPL-dShippedRelease-65 DEPL-dShippedRelease-66 DEPL-dShippedRelease-67 DEPL-dShippedRelease-68 DEPL-dShippedRelease-70 DEPL-dShippedRelease-71 DEPL-dShippedRelease-72 DEPL-dShippedRelease-73 DEPL-dShippedRelease-74 DEPL-dShippedRelease-75 DEPL-dShippedRelease-76 DEPL-dShippedRelease-77 DEPL-dShippedRelease-78 DEPL-dShippedRelease-79 DEPL-dShippedRelease-80 DEPL-dShippedRelease-81 DEPL-dShippedRelease-82 DEPL-dShippedRelease-83 DEPL-dShippedRelease-84 DEPL-dShippedRelease-85 DEPL-dShippedRelease-86 DEPL-dShippedRelease-87 DEPL-dShippedRelease-88 DEPL-dShippedRelease-89 DEPL-dShippedRelease-90 DEPL-dShippedRelease-91 DEPL-dShippedRelease-92 DEPL-dShippedRelease-93 DEPL-dShippedRelease-94 DEPL-dShippedRelease-95 DEPL-dShippedRelease-96 DEPL-dShippedRelease-97 DEPL-dShippedRelease-98 DEPL-dShippedRelease-99 DEPL-dShippedRelease-100 DEPL-dShippedRelease-101 DEPL-dShippedRelease-102 DEPL-dShippedRelease-103 DEPL-dShippedRelease-104 DEPL-dShippedRelease-105 DEPL-dShippedRelease-106 DEPL-dShippedRelease-108 DEPL-dShippedRelease-109 DEPL-dShippedRelease-110 DEPL-dShippedRelease-111 DEPL-dShippedRelease-112 DEPL-dShippedRelease-113 DEPL-dShippedRelease-114 DEPL-dShippedRelease-115 DEPL-dShippedRelease-116 DEPL-dShippedRelease-117 DEPL-dShippedRelease-118 DEPL-dShippedRelease-119 DEPL-dShippedRelease-120 DEPL-dShippedRelease-121 DEPL-dShippedRelease-122 DEPL-dShippedRelease-123 DEPL-dShippedRelease-124 DEPL-dShippedRelease-125 DEPL-dShippedRelease-126 DEPL-dShippedRelease-127 DEPL-dShippedRelease-128 DEPL-dShippedRelease-129 DEPL-dShippedRelease-130 DEPL-dShippedRelease-131 DEPL-dShippedRelease-132 DEPL-dShippedRelease-133 DEPL-dShippedRelease-134 DEPL-dShippedRelease-135 DEPL-dShippedRelease-136 DEPL-dShippedRelease-137 DEPL-dShippedRelease-138 DEPL-dShippedRelease-140 DEPL-dShippedRelease-141 DEPL-dShippedRelease-142 DEPL-dShippedRelease-143 DEPL-dShippedRelease-144 DEPL-dShippedRelease-145 |
| [2026-12-30-review-DEPL-dShippedRelease-1-closing-diff-review-area-b-round1.md](../reviews/2026-12-30-review-DEPL-dShippedRelease-1-closing-diff-review-area-b-round1.md) | diff-review | DEPL-dShippedRelease-1 DEPL-dShippedRelease-2 DEPL-dShippedRelease-3 DEPL-dShippedRelease-4 DEPL-dShippedRelease-5 DEPL-dShippedRelease-6 DEPL-dShippedRelease-7 DEPL-dShippedRelease-8 DEPL-dShippedRelease-9 DEPL-dShippedRelease-10 DEPL-dShippedRelease-11 DEPL-dShippedRelease-12 DEPL-dShippedRelease-13 DEPL-dShippedRelease-14 DEPL-dShippedRelease-15 DEPL-dShippedRelease-16 DEPL-dShippedRelease-17 DEPL-dShippedRelease-18 DEPL-dShippedRelease-19 DEPL-dShippedRelease-20 DEPL-dShippedRelease-21 DEPL-dShippedRelease-22 DEPL-dShippedRelease-23 DEPL-dShippedRelease-24 DEPL-dShippedRelease-25 DEPL-dShippedRelease-26 DEPL-dShippedRelease-27 DEPL-dShippedRelease-28 DEPL-dShippedRelease-29 DEPL-dShippedRelease-30 DEPL-dShippedRelease-31 DEPL-dShippedRelease-49 DEPL-dShippedRelease-50 DEPL-dShippedRelease-51 DEPL-dShippedRelease-52 DEPL-dShippedRelease-53 DEPL-dShippedRelease-54 DEPL-dShippedRelease-55 DEPL-dShippedRelease-56 DEPL-dShippedRelease-57 DEPL-dShippedRelease-58 DEPL-dShippedRelease-59 DEPL-dShippedRelease-60 DEPL-dShippedRelease-61 DEPL-dShippedRelease-62 DEPL-dShippedRelease-63 DEPL-dShippedRelease-64 DEPL-dShippedRelease-65 DEPL-dShippedRelease-66 DEPL-dShippedRelease-67 DEPL-dShippedRelease-68 DEPL-dShippedRelease-70 DEPL-dShippedRelease-71 DEPL-dShippedRelease-72 DEPL-dShippedRelease-73 DEPL-dShippedRelease-74 DEPL-dShippedRelease-75 DEPL-dShippedRelease-76 DEPL-dShippedRelease-77 DEPL-dShippedRelease-78 DEPL-dShippedRelease-79 DEPL-dShippedRelease-80 DEPL-dShippedRelease-81 DEPL-dShippedRelease-82 DEPL-dShippedRelease-83 DEPL-dShippedRelease-84 DEPL-dShippedRelease-85 DEPL-dShippedRelease-86 DEPL-dShippedRelease-87 DEPL-dShippedRelease-88 DEPL-dShippedRelease-89 DEPL-dShippedRelease-90 DEPL-dShippedRelease-91 DEPL-dShippedRelease-92 DEPL-dShippedRelease-93 DEPL-dShippedRelease-94 DEPL-dShippedRelease-95 DEPL-dShippedRelease-96 DEPL-dShippedRelease-97 DEPL-dShippedRelease-98 DEPL-dShippedRelease-99 DEPL-dShippedRelease-100 DEPL-dShippedRelease-101 DEPL-dShippedRelease-102 DEPL-dShippedRelease-103 DEPL-dShippedRelease-104 DEPL-dShippedRelease-105 DEPL-dShippedRelease-106 DEPL-dShippedRelease-108 DEPL-dShippedRelease-109 DEPL-dShippedRelease-110 DEPL-dShippedRelease-111 DEPL-dShippedRelease-112 DEPL-dShippedRelease-113 DEPL-dShippedRelease-114 DEPL-dShippedRelease-115 DEPL-dShippedRelease-116 DEPL-dShippedRelease-117 DEPL-dShippedRelease-118 DEPL-dShippedRelease-119 DEPL-dShippedRelease-120 DEPL-dShippedRelease-121 DEPL-dShippedRelease-122 DEPL-dShippedRelease-123 DEPL-dShippedRelease-124 DEPL-dShippedRelease-125 DEPL-dShippedRelease-126 DEPL-dShippedRelease-127 DEPL-dShippedRelease-128 DEPL-dShippedRelease-129 DEPL-dShippedRelease-130 DEPL-dShippedRelease-131 DEPL-dShippedRelease-132 DEPL-dShippedRelease-133 DEPL-dShippedRelease-134 DEPL-dShippedRelease-135 DEPL-dShippedRelease-136 DEPL-dShippedRelease-137 DEPL-dShippedRelease-138 DEPL-dShippedRelease-140 DEPL-dShippedRelease-141 DEPL-dShippedRelease-142 DEPL-dShippedRelease-143 DEPL-dShippedRelease-144 DEPL-dShippedRelease-145 |
| [2026-12-30-review-DEPL-dShippedRelease-1-closing-diff-review-area-c-round1.md](../reviews/2026-12-30-review-DEPL-dShippedRelease-1-closing-diff-review-area-c-round1.md) | diff-review | DEPL-dShippedRelease-1 DEPL-dShippedRelease-2 DEPL-dShippedRelease-3 DEPL-dShippedRelease-4 DEPL-dShippedRelease-5 DEPL-dShippedRelease-6 DEPL-dShippedRelease-7 DEPL-dShippedRelease-8 DEPL-dShippedRelease-9 DEPL-dShippedRelease-10 DEPL-dShippedRelease-11 DEPL-dShippedRelease-12 DEPL-dShippedRelease-13 DEPL-dShippedRelease-14 DEPL-dShippedRelease-15 DEPL-dShippedRelease-16 DEPL-dShippedRelease-17 DEPL-dShippedRelease-18 DEPL-dShippedRelease-19 DEPL-dShippedRelease-20 DEPL-dShippedRelease-21 DEPL-dShippedRelease-22 DEPL-dShippedRelease-23 DEPL-dShippedRelease-24 DEPL-dShippedRelease-25 DEPL-dShippedRelease-26 DEPL-dShippedRelease-27 DEPL-dShippedRelease-28 DEPL-dShippedRelease-29 DEPL-dShippedRelease-30 DEPL-dShippedRelease-31 DEPL-dShippedRelease-49 DEPL-dShippedRelease-50 DEPL-dShippedRelease-51 DEPL-dShippedRelease-52 DEPL-dShippedRelease-53 DEPL-dShippedRelease-54 DEPL-dShippedRelease-55 DEPL-dShippedRelease-56 DEPL-dShippedRelease-57 DEPL-dShippedRelease-58 DEPL-dShippedRelease-59 DEPL-dShippedRelease-60 DEPL-dShippedRelease-61 DEPL-dShippedRelease-62 DEPL-dShippedRelease-63 DEPL-dShippedRelease-64 DEPL-dShippedRelease-65 DEPL-dShippedRelease-66 DEPL-dShippedRelease-67 DEPL-dShippedRelease-68 DEPL-dShippedRelease-70 DEPL-dShippedRelease-71 DEPL-dShippedRelease-72 DEPL-dShippedRelease-73 DEPL-dShippedRelease-74 DEPL-dShippedRelease-75 DEPL-dShippedRelease-76 DEPL-dShippedRelease-77 DEPL-dShippedRelease-78 DEPL-dShippedRelease-79 DEPL-dShippedRelease-80 DEPL-dShippedRelease-81 DEPL-dShippedRelease-82 DEPL-dShippedRelease-83 DEPL-dShippedRelease-84 DEPL-dShippedRelease-85 DEPL-dShippedRelease-86 DEPL-dShippedRelease-87 DEPL-dShippedRelease-88 DEPL-dShippedRelease-89 DEPL-dShippedRelease-90 DEPL-dShippedRelease-91 DEPL-dShippedRelease-92 DEPL-dShippedRelease-93 DEPL-dShippedRelease-94 DEPL-dShippedRelease-95 DEPL-dShippedRelease-96 DEPL-dShippedRelease-97 DEPL-dShippedRelease-98 DEPL-dShippedRelease-99 DEPL-dShippedRelease-100 DEPL-dShippedRelease-101 DEPL-dShippedRelease-102 DEPL-dShippedRelease-103 DEPL-dShippedRelease-104 DEPL-dShippedRelease-105 DEPL-dShippedRelease-106 DEPL-dShippedRelease-108 DEPL-dShippedRelease-109 DEPL-dShippedRelease-110 DEPL-dShippedRelease-111 DEPL-dShippedRelease-112 DEPL-dShippedRelease-113 DEPL-dShippedRelease-114 DEPL-dShippedRelease-115 DEPL-dShippedRelease-116 DEPL-dShippedRelease-117 DEPL-dShippedRelease-118 DEPL-dShippedRelease-119 DEPL-dShippedRelease-120 DEPL-dShippedRelease-121 DEPL-dShippedRelease-122 DEPL-dShippedRelease-123 DEPL-dShippedRelease-124 DEPL-dShippedRelease-125 DEPL-dShippedRelease-126 DEPL-dShippedRelease-127 DEPL-dShippedRelease-128 DEPL-dShippedRelease-129 DEPL-dShippedRelease-130 DEPL-dShippedRelease-131 DEPL-dShippedRelease-132 DEPL-dShippedRelease-133 DEPL-dShippedRelease-134 DEPL-dShippedRelease-135 DEPL-dShippedRelease-136 DEPL-dShippedRelease-137 DEPL-dShippedRelease-138 DEPL-dShippedRelease-140 DEPL-dShippedRelease-141 DEPL-dShippedRelease-142 DEPL-dShippedRelease-143 DEPL-dShippedRelease-144 DEPL-dShippedRelease-145 |

<!-- /gen:spec-records -->

## 1. Goal

Close finding id 75 of `reviews/2026-10-30-review-DEPL-dShippedRelease-1-spec-audit-round1.md`,
HIGH, item H13. Each mode of `--lease acquire` refuses a build-lease tombstone except `--for draw`,
`--lease prune` refuses it, unit 4 S9 and AC8 require refusal after unlease, and S10 stops
`--landed`'s terminal write. README rule 1 makes a spec run and a build run of one slug normal, so a
spec run that walks to `deploy.unlease` leaves its slug unleasable, and one that skips the walk
leaves a live lease past `--landed`.

A run closed by carry-forward ends at `deploy.close` where its core verdict stood when `deploy.unlease` ran.
Where that close comes due only after the hand-over, it does not land yet, and S3 states what it prints.

Since this unit already works the build lease's acquire and release, it also builds what
DEPL-dShippedRelease-30's draw reads from the lease verb, the loop budget and placement, which that unit
had asked of dDeclaredLoop and dPlacedRequest (S5 to S9).

## 2. Scope (IN)

- **S1** — The test. `test_carry_forward_landing(slug, sha, root)` in `tools/loop/deploy_items.py` is
  true when the build's generated region at the landed commit `sha` holds a `DEFERRED` row, and refuses a
  commit that does not read here. The driver asks it through the verb `carry-forward --slug <slug> --sha
  <sha>` of the same file, whose line and exit must agree, so neither an unread commit nor a crash is
  taken for a landing that deferred nothing. Observed by AC1, AC3.
- **S2** — The hand-over. `run_unlease <slug> --as landed` on a true test writes the build lease by
  `--lease release build <slug>` with no `--as`, a hand-over, and no tombstone. The lease of each unit the
  landing deferred is released with it, since a tombstone there would refuse the next run the unit that
  landing owes it. Unit leases of terminal units take `--as landed` as before. `--deploy unlease` asked
  again prints `already handed over`, exit 0, and `--deploy notify` posts nothing once the build is handed
  over. Observed by AC1.
- **S3** — The term. `check_unleased` accepts a released build lease, and a released unit lease, when the
  test is true, and every other case as unit 4 S11 says. Such a run reaches `deploy.close` where the core
  verdict stood when `deploy.unlease` ran: that item's records landing carries row T3 while the lease is
  live, and `deploy.close` finds it. Where the close comes due later, `check_unleased` passes and the lander
  then refuses `--records-after-close`, since the lease reads `released`: `--deploy close` prints `records —
  held`, exit 3, with nothing landed, and the same command is asked again. Admitting a released lease to
  that mode is DEPL-dShippedRelease-94's. Observed by AC2.
- **S4** — The closing landing is unchanged: a tombstone, and AC8's refusal. Observed by AC3.
- **S5** — The root a patch draws on. `resolve_budget_root(slug, root)` in `tools/loop/budget.py`, beside
  `tools/loop/budget.py#derive_patch_origin`, which it extends: it reads `origin-slug` from
  `tools/loop/claim.py#read_claim_body` for `refs/gov/claims/<slug>` and walks until a claim holds none,
  falling back to the first `parents:` entry of the build's README where no claim exists, as
  `derive_patch_origin` reads it. A build with no origin is its own root; a cycle, or more than 32 steps,
  refuses naming the chain. `derive_patch_origin` answers the root that walk reaches from its first
  parent, so `budget.py origin` and `record_draw`'s patch arm name the root and never a middle build.
  Observed by AC4.
  **Readers:** by name: `tools/loop/budget.py`, in `record_draw` and the `origin` verb · by value:
  `tools/unattended/unattended.sh`, whose `check_patch_peers` takes the build the verb names and whose
  `run_budget_draw` holds that build's lease over the draw, so the two hold the root's from this unit until
  DEPL-dShippedRelease-30 S2, which removes that hold and the peers' check with it.
- **S6** — The cause. `tools/loop/budget.py#CAUSES` gains `release-retry`, so `check_draw_cause` admits it
  and the usage line lists it; every other cause, and the derived `patch:` cause, are unchanged. Observed
  by AC5.
- **S7** — The draw act. `unattended.sh --lease draw build <root> --row <row>`, an act of
  `tools/unattended/unattended.sh#run_lease_verb`: this session, holding a draw's `held` hold on `<root>`'s
  build lease, one whose `held` records reach a tombstone or S8's `hold: draw` line, writes one record with
  status `landed` at the hold's epoch, parented on the hold, whose one added body key `draw` holds `<row>`, so
  the append and the release are one commit and one push. It refuses, writing nothing, a row outside
  `draw · <cause> · <item> · <spent>/<total>`, a lease this session does not hold as a draw's hold, `no-hold`
  where it holds one that is none, and any kind but `build`. A draw is never queued: an unanswering remote
  refuses it `offline` under every `leases.offline`. `draw` joins the holder acts the no-session refusal names
  (TOOL-dPlacedRequest-40) and the usage line at the script's head. Observed by AC6.
- **S8** — `--for draw` over an absent ref. `--lease acquire build <slug> --for draw`, where the remote holds
  no ref for that lease, on a slug whose README's `**Build status:**` line reads a token of
  `tools/memory-tree/tree_lib.py#TERMINAL` at the advertised tip, creates the hold: `held`, parentless at
  epoch 1, or at the newest commit's epoch plus one where this node's feed holds a tombstone for it, which
  it takes as a present tombstone is taken. A closed build holding only a legacy claim, itself terminal, is
  drawn on as one with no lease, the hold parented on that claim. The minted record carries one more line,
  `hold: draw`, by which the claim table reads it as a draw's hold: it may have no tombstone beneath it, and
  a run's own hold can be parentless too. The driver reads the status through the verb `build-status` of
  `tools/loop/deploy_items.py`. On a README that reads live it refuses `live-root`, exit 1, naming the
  status; with no README it refuses `no-root`, exit 2. Every other absent-ref acquire is unchanged.
  Observed by AC7.
- **S9** — A patch from a landing intake. The `patch` arm of `tools/loop/placement.py#check_disposition_fact`
  admits a build not yet terminal when `python intake.py ratifies <key>`, found through the inline
  `resolve_kit_dir`, prints `ratifies · landing` for the request, the origin DEPL-dShippedRelease-13 S12
  builds. Every other origin, and an intake kit that does not resolve or answer, keeps the terminal
  requirement, and a terminal build passes as before. Observed by AC8.

S5, S6 and S7 build the deliverable of ask row DEPL-dShippedRelease-46, and S7, S8 and S9 that of ask row
DEPL-dShippedRelease-47, both folded here from DEPL-dShippedRelease-30 §8 F5 and F6; the build run closes
both rows when this unit lands.

## 3. Non-goals (OUT)

- The `--settle` write and the `aborted` writes: unit 4's non-goal stands.
- TOOL-dPlacedRequest-16's refusal set: read, not changed, beyond S8's absent-ref hold under `--for draw`.
- The draw's route, its retries and its answers, and the patch filing: DEPL-dShippedRelease-30's, which
  calls S5 to S9.

### Edges

- **consumes-from** `DEPL-dShippedRelease-4` — `run_unlease`, `check_unleased` and S10
- **hands-off** `DEPL-dShippedRelease-94` — S2's released lease, which that unit's late route admits (review id 8)
- **hands-off** `DEPL-dShippedRelease-95` — S3's term, which that unit reads by epoch (review id 96)
- **hands-off** `DEPL-dShippedRelease-106` — the text and code which the round-2 minors batch repairs (review ids 27, 50, 58, 60, 81, 100)
- **consumes-from** `DEPL-dShippedRelease-50` — `read_build_rows` and the spec-run rule, whose region reader this unit shares and whose question it does not ask (review id 50)
- **consumes-from** `DEPL-dShippedRelease-13` — S12's `landing` origin in intake.py, which S9's placement admits
- **hands-off** `DEPL-dShippedRelease-30` — `resolve_budget_root`, `release-retry`, `--lease draw`, `--for draw` over an absent ref and the landing-origin patch admission, which its root draw and its filing call (the 2026-12-04 ask fold, rows 16 and 17)
- **hands-off** `DEPL-dShippedRelease-123` — S2's hand-over, the record S4 reads (round-3 id 59)
- **hands-off** `DEPL-dShippedRelease-125` — the text and code which the round-3 minors batch repairs (round-3 ids 7, 58); this unit's pass mints `carry-forward --slug` beside `test_carry_forward_landing`

## 4. Design

### Evidence

- TOOL-dPlacedRequest-16 S3 and S7: every mode refuses a tombstone except `--for draw`, and `--lease prune` refuses it (report id 75).
- Report id 75 records that a hand-over alone leaves `deploy.close` held for ever, because `check_unleased` needs each lease terminal; S3 is that half.
- At HEAD `04fefcde5c`: `tools/loop/budget.py#CAUSES` holds no `release-retry` and no `resolve_budget_root`
  exists; `tools/loop/budget.py#derive_patch_origin` answers a patch's first parent; `--for draw` is legal on
  `acquire build` alone, the usage line names no `draw` act, and a create over an absent ref with a
  tombstone in the feed is refused `tombstone`
  (`tools/unattended/unattended.sh#run_lease_verb`); and `check_disposition_fact`'s `patch` arm requires a
  terminal build whatever the request's origin.
- S7's `landed` write passes the record door: its tombstone rule admits one where the tip read names the writer
  (`tools/memory-tree/gov_record.py#check_writer_binding`), and the hold S7 demands is the writer's own.
- `tools/loop/placement.py#check_intake_fact` already runs `intake.py ratifies <key>` through `resolve_kit_dir`, the read S9
  repeats for the origin word its line prints.

### Inventory

| Minted | Kind | Naming cell |
|---|---|---|
| `test_carry_forward_landing` | function, `tools/loop/deploy_items.py` | `py.function`, OK by `--suggest` at writing |
| `carry-forward`, `build-status` | verbs of `tools/loop/deploy_items.py`, which the driver asks | none |
| `resolve_budget_root` | function, `tools/loop/budget.py` | `py.function`, put to `--suggest` in the build pass |
| `release-retry` | a member of `CAUSES` | none |
| `--lease draw`, `--row` | an act of `--lease` and its flag | none |
| `draw`, `hold` | lease record body keys: a draw's row, and the mark `hold: draw` of a hold a draw mints | none |
| `live-root`, `no-root`, `no-hold` | refusals of `--lease` | none |
| `patch-of-patch`, `release-retry-cause` | `budget.py --fixture` plants | none |
| `patch-landing-origin` | a `placement.py --fixture` plant | none |
| `lease-draw` | a `deploy_fixture.py` case | none |
| `engine-two-runs`, `engine-unlease`, `draw-absent-ref` | other names of the cases `engine-two-runs-queue`, `engine-landed` and `lease-draw` | none |

### Files touched (estimate)

- `tools/unattended/unattended.sh`: S2, S7, S8
- `tools/unattended/unattended.test.sh`: a row for each new exit of the driver
- `tools/unattended/STOPS.template.md`, rendered to `memory/guides/UNATTENDED-STOPS.md`: the lease rules of S2, S7, S8
- `tools/unattended/VERBS.template.md`, rendered to `memory/guides/UNATTENDED-VERBS.md`: the acts and what they print
- `tools/loop/deploy_items.py`: S1, S3 and S8's `build-status`
- `tools/loop/budget.py`: S5, S6
- `tools/loop/placement.py`: S9
- `tools/loop/deploy_fixture.py`: the cases of §6
- `tools/loop/README.md`: the terms of S1 and S3, and the root of S5
- `help/deploy.md`: what `unlease` leaves, and the close that comes later
- `help/loop.md`: what a patch draws on, what a placement checks, and the draw's acts

## 5. Production-readiness checklist

- security — S7 is a new write act on a lease ref: it writes only on a hold this session holds, through the
  lease verb's compare-and-swap, and checks the row's grammar before any write. S9 loosens a refusal for a
  ratified `landing` intake alone.
- perf / scale — N/A — a read or a compare on a path that already runs once per landing.
- error / empty / loading states — the criteria of §6 name each refused and empty state.
- observability — each state prints the line §2 names, on green and red.
- risks — a run that defers its last unit by mistake hands the lease back and its slug stays
  leasable, which is what a deferred unit needs.
- testing — the criteria of §6 and the arm of §7.
- migration — N/A — the code it changes lands in this same build, so no installed state moves.
- user docs — `memory/guides/UNATTENDED-STOPS.md` and `memory/guides/UNATTENDED-VERBS.md`, each through its
  template, `tools/loop/README.md`, `help/deploy.md` and `help/loop.md` state between them what a patch draws
  on, what a placement checks and what `unlease` leaves.

## 6. Acceptance criteria

- **AC1** — When `python deploy_fixture.py --case engine-two-runs`, another name of the case
  `engine-two-runs-queue`, lands a spec run through `deploy.unlease`,
  `unattended.sh --lease acquire build fixture` then exits 0.
  Red when: the build run of a slug cannot lease it.
- **AC2** — When the same case reaches `deploy.close`, the default branch holds row T3 with `check_unleased`
  passing on the released lease.
  Red when: the spec run's close holds for ever on a released lease.
- **AC3** — When `--case engine-unlease`, another name of the case `engine-landed`, closes a build with no
  `DEFERRED` row, `--lease acquire build fixture` exits non-zero naming `tombstone`.
  Red when: a closed build can be re-leased, so the tombstone protects nothing.
- **AC4** — When `python budget.py --fixture --plant patch-of-patch` plants a root, a patch of it and a
  patch of that patch, each claim naming its origin, `python budget.py origin --build` of the last prints
  the root, `resolve_budget_root` answers the root for all three, and a planted two-claim cycle refuses
  naming both slugs.
  Red when: a patch of a patch names the middle build, or a cycle walks on.
- **AC5** — When `python budget.py --fixture --plant release-retry-cause` runs, `budget.py draw --cause
  release-retry --item item.release.promote` writes one row with that cause, and `--cause no-such` still
  refuses, its line listing `release-retry` in the closed set.
  Red when: the cause is refused, or the closed set opens.
- **AC6** — When `python deploy_fixture.py --case lease-draw` acquires `--for draw` over a planted
  tombstone and runs `--lease draw build fixture --row` with a well-formed row, it exits 0, `--lease status
  build fixture` reads `landed` at the hold's epoch, and the ref's tip is one commit past the hold, its body
  holding the `draw` key; the same act from a second session, and a malformed row, each exit non-zero with
  the tip unmoved.
  Red when: the append and the release are two commits, or a session not holding the hold writes.
- **AC7** — When `--case draw-absent-ref`, another name of the case `lease-draw`, acquires `--for draw` on a
  planted closed README with no lease ref, it exits 0 and `--lease status build fixture` reads `held` at epoch
  1; on a live README it exits 1 naming the status, and on a slug with no README it exits 2 naming `no-root`.
  Red when: a closed root with no tombstone cannot be drawn on, or an unknown slug mints a lease.
- **AC8** — When `python placement.py --fixture --plant patch-landing-origin` runs, a `patch` placement
  naming a live build passes `check` where a runtime kit the plant stands in answers `ratifies · landing` for
  the request, and is refused `not terminal` where that kit answers `ratifies · cadence`, another request, more
  words or nothing. Where that kit fails, and where the plant takes it out, the patch rule asked alone still
  answers `not terminal`, and the patch of a request with no intake record is refused by this tree's own kit.
  The answers are planted because `intake.py` ratifies no cadence receipt.
  Red when: a landing-origin patch is refused on a live root, or another origin passes on a live build.

## 7. Gates

`spec tokens (a spec's own names resolve)` · `memory hygiene` · `driver populations (verbs rowed, free-text verbs driven, conf keys defaulted)` · `scratch-guard self-test` · `tier2-review self-test` · `loop budget fixtures` · `loop placement fixtures` · `unattended kit gate` · `kit/dogfood doc parity` · `recall floor` · `recall floor arms`

New arm: tools/loop/deploy_fixture.py · covers AC1 AC2 AC3 · `engine-two-runs` in the world of `engine-two-runs-queue` and `engine-unlease` in that of `engine-landed`, its failing case a tombstone written on a carry-forward · none
New arm: tools/loop/deploy_fixture.py · covers AC6 AC7 · `lease-draw`, which `draw-absent-ref` names too, its failing case a draw that writes the row and the release as two commits · none
New arm: tools/loop/budget.py · covers AC4 AC5 · the `patch-of-patch` and `release-retry-cause` plants, its failing case a patch of a patch whose origin is the middle build · none
New arm: tools/loop/placement.py · covers AC8 · the `patch-landing-origin` plant, its failing case a live build refused under a `landing` intake · none
New arm: tools/unattended/unattended.test.sh · covers none · a row for each new exit of the driver, its failing case a crash of the `carry-forward` reader taken for a landing that deferred nothing · none

## 8. Open questions

none

## 9. Revision log

- rev-1 · 2026-10-30 · initial draft, promoted from review id 75 (HIGH, item H13) of the round-1 spec audit.
- rev-2 · 2026-11-01 · §3 · the Edges gain the mirror of each edge the round-2 spec audit's promoted units declare toward this unit (units 50, 94, 95, 106); no scope, design or criterion moved.
- rev-3 · 2026-11-01 · §3 · the Edges gain the mirror of each edge the round-3 spec audit's promoted units declare toward this unit (units 123, 125); no scope, design or criterion moved.
- rev-4 · 2026-12-03 · §7 · the leg line gains `driver populations (verbs rowed, free-text verbs driven, conf keys defaulted)`, `scratch-guard self-test` and `tier2-review self-test`, whose guards Files touched's `tools/unattended/unattended.sh` trips, as the spec-token checker named it at 7c685cecc, by the brief 2026-12-03-prompt-DEPL-dShippedRelease-1-spec-tokens-brief; nothing else moved.
- rev-5 · 2026-12-04 · §1, §2, §3, §4, §5, §6, §7 · this unit becomes the home of DEPL-dShippedRelease-30's two asks: S5 to S9, AC4 to AC8, their names, files, legs and arms build `resolve_budget_root`, `release-retry`, `--lease draw`, `--for draw` over an absent ref and the landing-origin patch admission, and the Edges hand them to unit 30 and consume S12's `landing` origin from DEPL-dShippedRelease-13, by the brief 2026-12-04-prompt-DEPL-dShippedRelease-21-askfold-brief and the record 2026-12-04-build-DEPL-dShippedRelease-1-askfold, rows 16, 17.
- rev-6 · 2026-12-26 · §2 S5, §4, §6 AC2, §7, §10 · re-grounded on HEAD `04fefcde5c`: S5 names its readers, the close's move is the landed row T3, the evidence is re-read at HEAD with the record door's rule and the landed intake read, the stops guide §5 promises joins Files touched with the legs it trips, and the retired reuse lookup gives way to the scout's record, by the brief 2026-12-26-prompt-DEPL-dShippedRelease-1-reground-brief. Correction pass, the same day, §2 S5, §6: the two driver readers hold the root's lease only until unit 30 removes that hold, and the fixture build is `fixture`, since the slug grammar refuses the two-letter `fx`.
- rev-7 · 2026-12-27 · §1, §2 S1 to S3, S7 and S8, §4 Inventory and Files touched, §5 user docs, §6 AC1 to AC3, AC7 and AC8, §7 · the built unit's deviation records folded, each checked against the pass commit `c36aeb1b33`: 2026-12-27-build-DEPL-dShippedRelease-69-deviation-907 (the test takes the landed commit, and the driver asks it and a build's status by a verb each), 2026-12-27-build-DEPL-dShippedRelease-69-deviation-908 (a deferred unit's lease is handed over with its build's), 2026-12-27-build-DEPL-dShippedRelease-69-deviation-909 (a hold a draw mints carries `hold: draw`, and a draw's refusals have their names), 2026-12-27-build-DEPL-dShippedRelease-69-deviation-910 (AC8 plants the intake's answers), 2026-12-27-build-DEPL-dShippedRelease-69-deviation-911 (a close that comes due after the hand-over is held, and AC2 states the row where it lands), 2026-12-27-build-DEPL-dShippedRelease-69-deviation-912 (the criteria's cases by the names they stand under, the driver suite's rows, and the files more the change is told on). No status, and no criterion's label, moved.

## 10. Reuse audit

The seam extended is DEPL-dShippedRelease-4's `run_deploy_items`. The scout's record,
`2026-10-30-build-DEPL-dShippedRelease-1-reuse-scout-a.md`, names no walker of items, and at
`04fefcde5c` the landed loop kit holds none: `tools/loop/loop_lib.py#derive_needs_order` orders items and
runs nothing. So no existing seam fits outside the parent's own
module. The recall probe surfaced scout A's row for unit 4 and report items B3 and H1, which agree
with this reading.
S5 to S9 extend landed code: `derive_patch_origin`, `CAUSES`, `run_lease_verb` and
`check_disposition_fact`.

Recall terms used:
`python tools/memory-recall/query.py "how does the deploy walk resume after a held item and which items hold the lease" --terms "deploy walk idempotent held exit run_deploy_items landing record tombstone lease unlease close"`
