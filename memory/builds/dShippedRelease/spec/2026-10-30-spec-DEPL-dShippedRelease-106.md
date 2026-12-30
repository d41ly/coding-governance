# DEPL-dShippedRelease-106 — The round-2 spec audit's 79 minors, batched: the rules units 49 to 78 left unstated, their failure states, and the records that named the wrong seam

**Status:** CLOSED · rev-14 · 2026-12-30 · node d · Tier-2 · base 04fefcde · streams deployer · order 33 · advances DEPL-dShippedRelease-32

**Derived:** PLAY-dClosedLoop-2

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-10-30-build-DEPL-dShippedRelease-1-agent-ledger.md](../build/2026-10-30-build-DEPL-dShippedRelease-1-agent-ledger.md) | log | DEPL-dShippedRelease-1 DEPL-dShippedRelease-2 DEPL-dShippedRelease-3 DEPL-dShippedRelease-4 DEPL-dShippedRelease-5 DEPL-dShippedRelease-6 DEPL-dShippedRelease-7 DEPL-dShippedRelease-8 DEPL-dShippedRelease-9 DEPL-dShippedRelease-10 DEPL-dShippedRelease-11 DEPL-dShippedRelease-12 DEPL-dShippedRelease-13 DEPL-dShippedRelease-14 DEPL-dShippedRelease-15 DEPL-dShippedRelease-16 DEPL-dShippedRelease-17 DEPL-dShippedRelease-18 DEPL-dShippedRelease-19 DEPL-dShippedRelease-20 DEPL-dShippedRelease-21 DEPL-dShippedRelease-22 DEPL-dShippedRelease-23 DEPL-dShippedRelease-24 DEPL-dShippedRelease-25 DEPL-dShippedRelease-26 DEPL-dShippedRelease-27 DEPL-dShippedRelease-28 DEPL-dShippedRelease-29 DEPL-dShippedRelease-30 DEPL-dShippedRelease-31 DEPL-dShippedRelease-49 DEPL-dShippedRelease-50 DEPL-dShippedRelease-51 DEPL-dShippedRelease-52 DEPL-dShippedRelease-53 DEPL-dShippedRelease-54 DEPL-dShippedRelease-55 DEPL-dShippedRelease-56 DEPL-dShippedRelease-57 DEPL-dShippedRelease-58 DEPL-dShippedRelease-59 DEPL-dShippedRelease-60 DEPL-dShippedRelease-61 DEPL-dShippedRelease-62 DEPL-dShippedRelease-63 DEPL-dShippedRelease-64 DEPL-dShippedRelease-65 DEPL-dShippedRelease-66 DEPL-dShippedRelease-67 DEPL-dShippedRelease-68 DEPL-dShippedRelease-69 DEPL-dShippedRelease-70 DEPL-dShippedRelease-71 DEPL-dShippedRelease-72 DEPL-dShippedRelease-73 DEPL-dShippedRelease-74 DEPL-dShippedRelease-75 DEPL-dShippedRelease-76 DEPL-dShippedRelease-77 DEPL-dShippedRelease-78 DEPL-dShippedRelease-79 DEPL-dShippedRelease-80 DEPL-dShippedRelease-81 DEPL-dShippedRelease-82 DEPL-dShippedRelease-83 DEPL-dShippedRelease-84 DEPL-dShippedRelease-85 DEPL-dShippedRelease-86 DEPL-dShippedRelease-87 DEPL-dShippedRelease-88 DEPL-dShippedRelease-89 DEPL-dShippedRelease-90 DEPL-dShippedRelease-91 DEPL-dShippedRelease-92 DEPL-dShippedRelease-93 DEPL-dShippedRelease-94 DEPL-dShippedRelease-95 DEPL-dShippedRelease-96 DEPL-dShippedRelease-97 DEPL-dShippedRelease-98 DEPL-dShippedRelease-99 DEPL-dShippedRelease-100 DEPL-dShippedRelease-101 DEPL-dShippedRelease-102 DEPL-dShippedRelease-103 DEPL-dShippedRelease-104 DEPL-dShippedRelease-105 DEPL-dShippedRelease-108 DEPL-dShippedRelease-109 DEPL-dShippedRelease-110 DEPL-dShippedRelease-111 DEPL-dShippedRelease-112 DEPL-dShippedRelease-113 DEPL-dShippedRelease-114 DEPL-dShippedRelease-115 DEPL-dShippedRelease-116 DEPL-dShippedRelease-117 DEPL-dShippedRelease-118 DEPL-dShippedRelease-119 DEPL-dShippedRelease-120 DEPL-dShippedRelease-121 DEPL-dShippedRelease-122 DEPL-dShippedRelease-123 DEPL-dShippedRelease-124 DEPL-dShippedRelease-125 DEPL-dShippedRelease-126 DEPL-dShippedRelease-127 DEPL-dShippedRelease-128 DEPL-dShippedRelease-129 DEPL-dShippedRelease-130 DEPL-dShippedRelease-131 DEPL-dShippedRelease-132 DEPL-dShippedRelease-133 DEPL-dShippedRelease-134 DEPL-dShippedRelease-135 DEPL-dShippedRelease-136 DEPL-dShippedRelease-137 DEPL-dShippedRelease-138 DEPL-dShippedRelease-140 DEPL-dShippedRelease-141 DEPL-dShippedRelease-142 DEPL-dShippedRelease-143 DEPL-dShippedRelease-144 DEPL-dShippedRelease-145 DEPL-dShippedRelease-178 DEPL-dShippedRelease-179 |
| [2026-11-01-build-DEPL-dShippedRelease-133-token-fix-return.md](../build/2026-11-01-build-DEPL-dShippedRelease-133-token-fix-return.md) | research | DEPL-dShippedRelease-133 DEPL-dShippedRelease-128 DEPL-dShippedRelease-126 DEPL-dShippedRelease-127 DEPL-dShippedRelease-138 |
| [2026-11-01-build-DEPL-dShippedRelease-79-round2-disposal-return.md](../build/2026-11-01-build-DEPL-dShippedRelease-79-round2-disposal-return.md) | research | DEPL-dShippedRelease-79 DEPL-dShippedRelease-80 DEPL-dShippedRelease-81 DEPL-dShippedRelease-82 DEPL-dShippedRelease-83 DEPL-dShippedRelease-84 DEPL-dShippedRelease-85 DEPL-dShippedRelease-86 DEPL-dShippedRelease-87 DEPL-dShippedRelease-88 DEPL-dShippedRelease-89 DEPL-dShippedRelease-90 DEPL-dShippedRelease-91 DEPL-dShippedRelease-92 DEPL-dShippedRelease-93 DEPL-dShippedRelease-94 DEPL-dShippedRelease-95 DEPL-dShippedRelease-96 DEPL-dShippedRelease-97 DEPL-dShippedRelease-98 DEPL-dShippedRelease-99 DEPL-dShippedRelease-100 DEPL-dShippedRelease-101 DEPL-dShippedRelease-102 DEPL-dShippedRelease-103 DEPL-dShippedRelease-104 DEPL-dShippedRelease-105 |
| [2026-12-26-build-DEPL-dShippedRelease-1-role-metrics.tsv](../build/2026-12-26-build-DEPL-dShippedRelease-1-role-metrics.tsv) | log | DEPL-dShippedRelease-1 DEPL-dShippedRelease-2 DEPL-dShippedRelease-3 DEPL-dShippedRelease-4 DEPL-dShippedRelease-5 DEPL-dShippedRelease-6 DEPL-dShippedRelease-7 DEPL-dShippedRelease-8 DEPL-dShippedRelease-9 DEPL-dShippedRelease-10 DEPL-dShippedRelease-11 DEPL-dShippedRelease-12 DEPL-dShippedRelease-13 DEPL-dShippedRelease-14 DEPL-dShippedRelease-15 DEPL-dShippedRelease-16 DEPL-dShippedRelease-17 DEPL-dShippedRelease-18 DEPL-dShippedRelease-19 DEPL-dShippedRelease-20 DEPL-dShippedRelease-21 DEPL-dShippedRelease-22 DEPL-dShippedRelease-23 DEPL-dShippedRelease-24 DEPL-dShippedRelease-25 DEPL-dShippedRelease-26 DEPL-dShippedRelease-27 DEPL-dShippedRelease-28 DEPL-dShippedRelease-29 DEPL-dShippedRelease-30 DEPL-dShippedRelease-31 DEPL-dShippedRelease-49 DEPL-dShippedRelease-50 DEPL-dShippedRelease-51 DEPL-dShippedRelease-52 DEPL-dShippedRelease-53 DEPL-dShippedRelease-54 DEPL-dShippedRelease-55 DEPL-dShippedRelease-56 DEPL-dShippedRelease-57 DEPL-dShippedRelease-58 DEPL-dShippedRelease-59 DEPL-dShippedRelease-60 DEPL-dShippedRelease-61 DEPL-dShippedRelease-62 DEPL-dShippedRelease-63 DEPL-dShippedRelease-64 DEPL-dShippedRelease-65 DEPL-dShippedRelease-66 DEPL-dShippedRelease-67 DEPL-dShippedRelease-68 DEPL-dShippedRelease-69 DEPL-dShippedRelease-70 DEPL-dShippedRelease-71 DEPL-dShippedRelease-72 DEPL-dShippedRelease-73 DEPL-dShippedRelease-74 DEPL-dShippedRelease-75 DEPL-dShippedRelease-76 DEPL-dShippedRelease-77 DEPL-dShippedRelease-78 DEPL-dShippedRelease-79 DEPL-dShippedRelease-80 DEPL-dShippedRelease-81 DEPL-dShippedRelease-82 DEPL-dShippedRelease-83 DEPL-dShippedRelease-84 DEPL-dShippedRelease-85 DEPL-dShippedRelease-86 DEPL-dShippedRelease-87 DEPL-dShippedRelease-88 DEPL-dShippedRelease-89 DEPL-dShippedRelease-90 DEPL-dShippedRelease-91 DEPL-dShippedRelease-92 DEPL-dShippedRelease-93 DEPL-dShippedRelease-94 DEPL-dShippedRelease-95 DEPL-dShippedRelease-96 DEPL-dShippedRelease-97 DEPL-dShippedRelease-98 DEPL-dShippedRelease-99 DEPL-dShippedRelease-100 DEPL-dShippedRelease-101 DEPL-dShippedRelease-102 DEPL-dShippedRelease-103 DEPL-dShippedRelease-104 DEPL-dShippedRelease-105 DEPL-dShippedRelease-108 DEPL-dShippedRelease-109 DEPL-dShippedRelease-110 DEPL-dShippedRelease-111 DEPL-dShippedRelease-112 DEPL-dShippedRelease-113 DEPL-dShippedRelease-114 DEPL-dShippedRelease-115 DEPL-dShippedRelease-116 DEPL-dShippedRelease-117 DEPL-dShippedRelease-118 DEPL-dShippedRelease-119 DEPL-dShippedRelease-120 DEPL-dShippedRelease-121 DEPL-dShippedRelease-122 DEPL-dShippedRelease-123 DEPL-dShippedRelease-124 DEPL-dShippedRelease-125 DEPL-dShippedRelease-126 DEPL-dShippedRelease-127 DEPL-dShippedRelease-128 DEPL-dShippedRelease-129 DEPL-dShippedRelease-130 DEPL-dShippedRelease-131 DEPL-dShippedRelease-132 DEPL-dShippedRelease-133 DEPL-dShippedRelease-134 DEPL-dShippedRelease-135 DEPL-dShippedRelease-136 DEPL-dShippedRelease-137 DEPL-dShippedRelease-138 DEPL-dShippedRelease-140 DEPL-dShippedRelease-141 DEPL-dShippedRelease-142 DEPL-dShippedRelease-143 DEPL-dShippedRelease-144 DEPL-dShippedRelease-145 DEPL-dShippedRelease-178 DEPL-dShippedRelease-179 |
| [2026-12-30-build-DEPL-dShippedRelease-106-1-acceptance-ledger.md](../build/2026-12-30-build-DEPL-dShippedRelease-106-1-acceptance-ledger.md) | log | — |
| [2026-12-30-build-DEPL-dShippedRelease-106-deviation-1307.md](../build/2026-12-30-build-DEPL-dShippedRelease-106-deviation-1307.md) | deviation | — |
| [2026-12-30-build-DEPL-dShippedRelease-106-deviation-1308.md](../build/2026-12-30-build-DEPL-dShippedRelease-106-deviation-1308.md) | deviation | — |
| [2026-12-30-build-DEPL-dShippedRelease-106-deviation-1309.md](../build/2026-12-30-build-DEPL-dShippedRelease-106-deviation-1309.md) | deviation | — |
| [2026-12-30-build-DEPL-dShippedRelease-106-deviation-1310.md](../build/2026-12-30-build-DEPL-dShippedRelease-106-deviation-1310.md) | deviation | — |
| [2026-12-30-build-DEPL-dShippedRelease-106-deviation-1311.md](../build/2026-12-30-build-DEPL-dShippedRelease-106-deviation-1311.md) | deviation | — |
| [2026-12-30-build-DEPL-dShippedRelease-106-deviation-1312.md](../build/2026-12-30-build-DEPL-dShippedRelease-106-deviation-1312.md) | deviation | — |
| [2026-12-30-build-DEPL-dShippedRelease-106-deviation-1313.md](../build/2026-12-30-build-DEPL-dShippedRelease-106-deviation-1313.md) | deviation | — |
| [2026-12-30-build-DEPL-dShippedRelease-106-deviation-1314.md](../build/2026-12-30-build-DEPL-dShippedRelease-106-deviation-1314.md) | deviation | — |
| [2026-12-30-build-DEPL-dShippedRelease-106-deviation-1315.md](../build/2026-12-30-build-DEPL-dShippedRelease-106-deviation-1315.md) | deviation | — |
| [2026-12-30-build-DEPL-dShippedRelease-106-deviation-1316.md](../build/2026-12-30-build-DEPL-dShippedRelease-106-deviation-1316.md) | deviation | — |
| [2026-12-30-build-DEPL-dShippedRelease-106-deviation-1317.md](../build/2026-12-30-build-DEPL-dShippedRelease-106-deviation-1317.md) | deviation | — |
| [2026-12-30-build-DEPL-dShippedRelease-106-deviation-1318.md](../build/2026-12-30-build-DEPL-dShippedRelease-106-deviation-1318.md) | deviation | — |
| [2026-12-30-build-DEPL-dShippedRelease-106-deviation-1319.md](../build/2026-12-30-build-DEPL-dShippedRelease-106-deviation-1319.md) | deviation | — |
| [2026-12-30-build-DEPL-dShippedRelease-106-deviation-1320.md](../build/2026-12-30-build-DEPL-dShippedRelease-106-deviation-1320.md) | deviation | — |
| [2026-12-30-build-DEPL-dShippedRelease-106-deviation-1321.md](../build/2026-12-30-build-DEPL-dShippedRelease-106-deviation-1321.md) | deviation | — |
| [2026-12-30-build-DEPL-dShippedRelease-106-deviation-1322.md](../build/2026-12-30-build-DEPL-dShippedRelease-106-deviation-1322.md) | deviation | — |
| [2026-12-30-build-DEPL-dShippedRelease-106-deviation-1323.md](../build/2026-12-30-build-DEPL-dShippedRelease-106-deviation-1323.md) | deviation | — |
| [2026-12-30-build-DEPL-dShippedRelease-106-deviation-1324.md](../build/2026-12-30-build-DEPL-dShippedRelease-106-deviation-1324.md) | deviation | — |
| [2026-12-30-build-DEPL-dShippedRelease-106-triage.md](../build/2026-12-30-build-DEPL-dShippedRelease-106-triage.md) | research | — |
| [2026-12-30-build-DEPL-dShippedRelease-106-widen-72.md](../build/2026-12-30-build-DEPL-dShippedRelease-106-widen-72.md) | widen | — |
| [2026-12-30-build-DEPL-dShippedRelease-106-widen-73.md](../build/2026-12-30-build-DEPL-dShippedRelease-106-widen-73.md) | widen | — |
| [2026-12-30-build-DEPL-dShippedRelease-106-widen-74.md](../build/2026-12-30-build-DEPL-dShippedRelease-106-widen-74.md) | widen | — |
| [2026-12-30-build-DEPL-dShippedRelease-106-widen-75.md](../build/2026-12-30-build-DEPL-dShippedRelease-106-widen-75.md) | widen | — |
| [2026-12-30-build-DEPL-dShippedRelease-106-widen-76.md](../build/2026-12-30-build-DEPL-dShippedRelease-106-widen-76.md) | widen | — |
| [2026-12-26-prompt-DEPL-dShippedRelease-106-1-spec-writer.md](../prompts/2026-12-26-prompt-DEPL-dShippedRelease-106-1-spec-writer.md) | log | — |
| [2026-12-30-prompt-DEPL-dShippedRelease-106-1-prompt-writer.md](../prompts/2026-12-30-prompt-DEPL-dShippedRelease-106-1-prompt-writer.md) | log | — |
| [2026-12-30-prompt-DEPL-dShippedRelease-106-2-spec-writer.md](../prompts/2026-12-30-prompt-DEPL-dShippedRelease-106-2-spec-writer.md) | log | — |
| [2026-12-30-prompt-DEPL-dShippedRelease-106-build-brief.md](../prompts/2026-12-30-prompt-DEPL-dShippedRelease-106-build-brief.md) | research | — |
| [2026-12-30-prompt-DEPL-dShippedRelease-106-fold.md](../prompts/2026-12-30-prompt-DEPL-dShippedRelease-106-fold.md) | research | — |
| [2026-11-01-review-DEPL-dShippedRelease-79-spec-audit-round1.md](../reviews/2026-11-01-review-DEPL-dShippedRelease-79-spec-audit-round1.md) | spec-audit | DEPL-dShippedRelease-100 DEPL-dShippedRelease-81 DEPL-dShippedRelease-82 DEPL-dShippedRelease-93 DEPL-dShippedRelease-103 DEPL-dShippedRelease-92 DEPL-dShippedRelease-94 DEPL-dShippedRelease-95 DEPL-dShippedRelease-79 DEPL-dShippedRelease-80 DEPL-dShippedRelease-83 DEPL-dShippedRelease-84 DEPL-dShippedRelease-85 DEPL-dShippedRelease-90 DEPL-dShippedRelease-86 DEPL-dShippedRelease-91 DEPL-dShippedRelease-105 DEPL-dShippedRelease-101 DEPL-dShippedRelease-102 DEPL-dShippedRelease-104 DEPL-dShippedRelease-96 DEPL-dShippedRelease-97 DEPL-dShippedRelease-98 DEPL-dShippedRelease-99 DEPL-dShippedRelease-87 DEPL-dShippedRelease-88 DEPL-dShippedRelease-89 |
| [2026-12-30-review-DEPL-dShippedRelease-1-closing-diff-review-area-a-round1.md](../reviews/2026-12-30-review-DEPL-dShippedRelease-1-closing-diff-review-area-a-round1.md) | diff-review | DEPL-dShippedRelease-1 DEPL-dShippedRelease-2 DEPL-dShippedRelease-3 DEPL-dShippedRelease-4 DEPL-dShippedRelease-5 DEPL-dShippedRelease-6 DEPL-dShippedRelease-7 DEPL-dShippedRelease-8 DEPL-dShippedRelease-9 DEPL-dShippedRelease-10 DEPL-dShippedRelease-11 DEPL-dShippedRelease-12 DEPL-dShippedRelease-13 DEPL-dShippedRelease-14 DEPL-dShippedRelease-15 DEPL-dShippedRelease-16 DEPL-dShippedRelease-17 DEPL-dShippedRelease-18 DEPL-dShippedRelease-19 DEPL-dShippedRelease-20 DEPL-dShippedRelease-21 DEPL-dShippedRelease-22 DEPL-dShippedRelease-23 DEPL-dShippedRelease-24 DEPL-dShippedRelease-25 DEPL-dShippedRelease-26 DEPL-dShippedRelease-27 DEPL-dShippedRelease-28 DEPL-dShippedRelease-29 DEPL-dShippedRelease-30 DEPL-dShippedRelease-31 DEPL-dShippedRelease-49 DEPL-dShippedRelease-50 DEPL-dShippedRelease-51 DEPL-dShippedRelease-52 DEPL-dShippedRelease-53 DEPL-dShippedRelease-54 DEPL-dShippedRelease-55 DEPL-dShippedRelease-56 DEPL-dShippedRelease-57 DEPL-dShippedRelease-58 DEPL-dShippedRelease-59 DEPL-dShippedRelease-60 DEPL-dShippedRelease-61 DEPL-dShippedRelease-62 DEPL-dShippedRelease-63 DEPL-dShippedRelease-64 DEPL-dShippedRelease-65 DEPL-dShippedRelease-66 DEPL-dShippedRelease-67 DEPL-dShippedRelease-68 DEPL-dShippedRelease-69 DEPL-dShippedRelease-70 DEPL-dShippedRelease-71 DEPL-dShippedRelease-72 DEPL-dShippedRelease-73 DEPL-dShippedRelease-74 DEPL-dShippedRelease-75 DEPL-dShippedRelease-76 DEPL-dShippedRelease-77 DEPL-dShippedRelease-78 DEPL-dShippedRelease-79 DEPL-dShippedRelease-80 DEPL-dShippedRelease-81 DEPL-dShippedRelease-82 DEPL-dShippedRelease-83 DEPL-dShippedRelease-84 DEPL-dShippedRelease-85 DEPL-dShippedRelease-86 DEPL-dShippedRelease-87 DEPL-dShippedRelease-88 DEPL-dShippedRelease-89 DEPL-dShippedRelease-90 DEPL-dShippedRelease-91 DEPL-dShippedRelease-92 DEPL-dShippedRelease-93 DEPL-dShippedRelease-94 DEPL-dShippedRelease-95 DEPL-dShippedRelease-96 DEPL-dShippedRelease-97 DEPL-dShippedRelease-98 DEPL-dShippedRelease-99 DEPL-dShippedRelease-100 DEPL-dShippedRelease-101 DEPL-dShippedRelease-102 DEPL-dShippedRelease-103 DEPL-dShippedRelease-104 DEPL-dShippedRelease-105 DEPL-dShippedRelease-108 DEPL-dShippedRelease-109 DEPL-dShippedRelease-110 DEPL-dShippedRelease-111 DEPL-dShippedRelease-112 DEPL-dShippedRelease-113 DEPL-dShippedRelease-114 DEPL-dShippedRelease-115 DEPL-dShippedRelease-116 DEPL-dShippedRelease-117 DEPL-dShippedRelease-118 DEPL-dShippedRelease-119 DEPL-dShippedRelease-120 DEPL-dShippedRelease-121 DEPL-dShippedRelease-122 DEPL-dShippedRelease-123 DEPL-dShippedRelease-124 DEPL-dShippedRelease-125 DEPL-dShippedRelease-126 DEPL-dShippedRelease-127 DEPL-dShippedRelease-128 DEPL-dShippedRelease-129 DEPL-dShippedRelease-130 DEPL-dShippedRelease-131 DEPL-dShippedRelease-132 DEPL-dShippedRelease-133 DEPL-dShippedRelease-134 DEPL-dShippedRelease-135 DEPL-dShippedRelease-136 DEPL-dShippedRelease-137 DEPL-dShippedRelease-138 DEPL-dShippedRelease-140 DEPL-dShippedRelease-141 DEPL-dShippedRelease-142 DEPL-dShippedRelease-143 DEPL-dShippedRelease-144 DEPL-dShippedRelease-145 |
| [2026-12-30-review-DEPL-dShippedRelease-1-closing-diff-review-area-b-round1.md](../reviews/2026-12-30-review-DEPL-dShippedRelease-1-closing-diff-review-area-b-round1.md) | diff-review | DEPL-dShippedRelease-1 DEPL-dShippedRelease-2 DEPL-dShippedRelease-3 DEPL-dShippedRelease-4 DEPL-dShippedRelease-5 DEPL-dShippedRelease-6 DEPL-dShippedRelease-7 DEPL-dShippedRelease-8 DEPL-dShippedRelease-9 DEPL-dShippedRelease-10 DEPL-dShippedRelease-11 DEPL-dShippedRelease-12 DEPL-dShippedRelease-13 DEPL-dShippedRelease-14 DEPL-dShippedRelease-15 DEPL-dShippedRelease-16 DEPL-dShippedRelease-17 DEPL-dShippedRelease-18 DEPL-dShippedRelease-19 DEPL-dShippedRelease-20 DEPL-dShippedRelease-21 DEPL-dShippedRelease-22 DEPL-dShippedRelease-23 DEPL-dShippedRelease-24 DEPL-dShippedRelease-25 DEPL-dShippedRelease-26 DEPL-dShippedRelease-27 DEPL-dShippedRelease-28 DEPL-dShippedRelease-29 DEPL-dShippedRelease-30 DEPL-dShippedRelease-31 DEPL-dShippedRelease-49 DEPL-dShippedRelease-50 DEPL-dShippedRelease-51 DEPL-dShippedRelease-52 DEPL-dShippedRelease-53 DEPL-dShippedRelease-54 DEPL-dShippedRelease-55 DEPL-dShippedRelease-56 DEPL-dShippedRelease-57 DEPL-dShippedRelease-58 DEPL-dShippedRelease-59 DEPL-dShippedRelease-60 DEPL-dShippedRelease-61 DEPL-dShippedRelease-62 DEPL-dShippedRelease-63 DEPL-dShippedRelease-64 DEPL-dShippedRelease-65 DEPL-dShippedRelease-66 DEPL-dShippedRelease-67 DEPL-dShippedRelease-68 DEPL-dShippedRelease-69 DEPL-dShippedRelease-70 DEPL-dShippedRelease-71 DEPL-dShippedRelease-72 DEPL-dShippedRelease-73 DEPL-dShippedRelease-74 DEPL-dShippedRelease-75 DEPL-dShippedRelease-76 DEPL-dShippedRelease-77 DEPL-dShippedRelease-78 DEPL-dShippedRelease-79 DEPL-dShippedRelease-80 DEPL-dShippedRelease-81 DEPL-dShippedRelease-82 DEPL-dShippedRelease-83 DEPL-dShippedRelease-84 DEPL-dShippedRelease-85 DEPL-dShippedRelease-86 DEPL-dShippedRelease-87 DEPL-dShippedRelease-88 DEPL-dShippedRelease-89 DEPL-dShippedRelease-90 DEPL-dShippedRelease-91 DEPL-dShippedRelease-92 DEPL-dShippedRelease-93 DEPL-dShippedRelease-94 DEPL-dShippedRelease-95 DEPL-dShippedRelease-96 DEPL-dShippedRelease-97 DEPL-dShippedRelease-98 DEPL-dShippedRelease-99 DEPL-dShippedRelease-100 DEPL-dShippedRelease-101 DEPL-dShippedRelease-102 DEPL-dShippedRelease-103 DEPL-dShippedRelease-104 DEPL-dShippedRelease-105 DEPL-dShippedRelease-108 DEPL-dShippedRelease-109 DEPL-dShippedRelease-110 DEPL-dShippedRelease-111 DEPL-dShippedRelease-112 DEPL-dShippedRelease-113 DEPL-dShippedRelease-114 DEPL-dShippedRelease-115 DEPL-dShippedRelease-116 DEPL-dShippedRelease-117 DEPL-dShippedRelease-118 DEPL-dShippedRelease-119 DEPL-dShippedRelease-120 DEPL-dShippedRelease-121 DEPL-dShippedRelease-122 DEPL-dShippedRelease-123 DEPL-dShippedRelease-124 DEPL-dShippedRelease-125 DEPL-dShippedRelease-126 DEPL-dShippedRelease-127 DEPL-dShippedRelease-128 DEPL-dShippedRelease-129 DEPL-dShippedRelease-130 DEPL-dShippedRelease-131 DEPL-dShippedRelease-132 DEPL-dShippedRelease-133 DEPL-dShippedRelease-134 DEPL-dShippedRelease-135 DEPL-dShippedRelease-136 DEPL-dShippedRelease-137 DEPL-dShippedRelease-138 DEPL-dShippedRelease-140 DEPL-dShippedRelease-141 DEPL-dShippedRelease-142 DEPL-dShippedRelease-143 DEPL-dShippedRelease-144 DEPL-dShippedRelease-145 |
| [2026-12-30-review-DEPL-dShippedRelease-1-closing-diff-review-area-c-round1.md](../reviews/2026-12-30-review-DEPL-dShippedRelease-1-closing-diff-review-area-c-round1.md) | diff-review | DEPL-dShippedRelease-1 DEPL-dShippedRelease-2 DEPL-dShippedRelease-3 DEPL-dShippedRelease-4 DEPL-dShippedRelease-5 DEPL-dShippedRelease-6 DEPL-dShippedRelease-7 DEPL-dShippedRelease-8 DEPL-dShippedRelease-9 DEPL-dShippedRelease-10 DEPL-dShippedRelease-11 DEPL-dShippedRelease-12 DEPL-dShippedRelease-13 DEPL-dShippedRelease-14 DEPL-dShippedRelease-15 DEPL-dShippedRelease-16 DEPL-dShippedRelease-17 DEPL-dShippedRelease-18 DEPL-dShippedRelease-19 DEPL-dShippedRelease-20 DEPL-dShippedRelease-21 DEPL-dShippedRelease-22 DEPL-dShippedRelease-23 DEPL-dShippedRelease-24 DEPL-dShippedRelease-25 DEPL-dShippedRelease-26 DEPL-dShippedRelease-27 DEPL-dShippedRelease-28 DEPL-dShippedRelease-29 DEPL-dShippedRelease-30 DEPL-dShippedRelease-31 DEPL-dShippedRelease-49 DEPL-dShippedRelease-50 DEPL-dShippedRelease-51 DEPL-dShippedRelease-52 DEPL-dShippedRelease-53 DEPL-dShippedRelease-54 DEPL-dShippedRelease-55 DEPL-dShippedRelease-56 DEPL-dShippedRelease-57 DEPL-dShippedRelease-58 DEPL-dShippedRelease-59 DEPL-dShippedRelease-60 DEPL-dShippedRelease-61 DEPL-dShippedRelease-62 DEPL-dShippedRelease-63 DEPL-dShippedRelease-64 DEPL-dShippedRelease-65 DEPL-dShippedRelease-66 DEPL-dShippedRelease-67 DEPL-dShippedRelease-68 DEPL-dShippedRelease-69 DEPL-dShippedRelease-70 DEPL-dShippedRelease-71 DEPL-dShippedRelease-72 DEPL-dShippedRelease-73 DEPL-dShippedRelease-74 DEPL-dShippedRelease-75 DEPL-dShippedRelease-76 DEPL-dShippedRelease-77 DEPL-dShippedRelease-78 DEPL-dShippedRelease-79 DEPL-dShippedRelease-80 DEPL-dShippedRelease-81 DEPL-dShippedRelease-82 DEPL-dShippedRelease-83 DEPL-dShippedRelease-84 DEPL-dShippedRelease-85 DEPL-dShippedRelease-86 DEPL-dShippedRelease-87 DEPL-dShippedRelease-88 DEPL-dShippedRelease-89 DEPL-dShippedRelease-90 DEPL-dShippedRelease-91 DEPL-dShippedRelease-92 DEPL-dShippedRelease-93 DEPL-dShippedRelease-94 DEPL-dShippedRelease-95 DEPL-dShippedRelease-96 DEPL-dShippedRelease-97 DEPL-dShippedRelease-98 DEPL-dShippedRelease-99 DEPL-dShippedRelease-100 DEPL-dShippedRelease-101 DEPL-dShippedRelease-102 DEPL-dShippedRelease-103 DEPL-dShippedRelease-104 DEPL-dShippedRelease-105 DEPL-dShippedRelease-108 DEPL-dShippedRelease-109 DEPL-dShippedRelease-110 DEPL-dShippedRelease-111 DEPL-dShippedRelease-112 DEPL-dShippedRelease-113 DEPL-dShippedRelease-114 DEPL-dShippedRelease-115 DEPL-dShippedRelease-116 DEPL-dShippedRelease-117 DEPL-dShippedRelease-118 DEPL-dShippedRelease-119 DEPL-dShippedRelease-120 DEPL-dShippedRelease-121 DEPL-dShippedRelease-122 DEPL-dShippedRelease-123 DEPL-dShippedRelease-124 DEPL-dShippedRelease-125 DEPL-dShippedRelease-126 DEPL-dShippedRelease-127 DEPL-dShippedRelease-128 DEPL-dShippedRelease-129 DEPL-dShippedRelease-130 DEPL-dShippedRelease-131 DEPL-dShippedRelease-132 DEPL-dShippedRelease-133 DEPL-dShippedRelease-134 DEPL-dShippedRelease-135 DEPL-dShippedRelease-136 DEPL-dShippedRelease-137 DEPL-dShippedRelease-138 DEPL-dShippedRelease-140 DEPL-dShippedRelease-141 DEPL-dShippedRelease-142 DEPL-dShippedRelease-143 DEPL-dShippedRelease-144 DEPL-dShippedRelease-145 |

<!-- /gen:spec-records -->

## 1. Goal

The round-2 spec audit, `reviews/2026-10-30-review-DEPL-dShippedRelease-49-spec-audit-round1.md`, confirmed 106 findings, and DEPL-dShippedRelease-79 to -105 take its
8 blockers and 19 highs. This unit is BUILD-METHOD M4's batch of its 60 MEDIUM and 19 LOW by raw id, one
scope item per id, in report order, M1 to M41 and then L1 to L16. They land on 38 units, so it repairs
no unit in particular and builds last, order 33, above every unit in this build.

Every id: M1 9, 71; M2 10, 31, 55, 90; M3 11; M4 12, 34, 101; M5 13, 68; M6 14, 102; M7 15; M8 16, 39, 56, 73; M9 17, 113; M10 18, 74; M11 19, 40; M12 20; M13 21, 38; M14 23, 92; M15 32; M16 99; M17 37, 76; M18 41; M19 50; M20 53; M21 54; M22 57; M23 59, 110; M24 75; M25 77; M26 78; M27 79; M28 80, 106; M29 82; M30 97; M31 98; M32 100; M33 103; M34 104; M35 105; M36 107; M37 108; M38 109; M39 111; M40 112; M41 114; L1 25; L2 26, 81, 85; L3 27; L4 42; L5 43; L6 44; L7 45; L8 46, 84; L9 51; L10 58; L11 60; L12 61; L13 62; L14 63; L15 64; L16 65.

## 2. Scope (IN)

- **S1** — id 9, M1, landing on unit 66. `ended-legs.txt`'s row population (unit 66 S1) and its stale test (S4) read every non-terminal spec, DEFERRED included, and the hit arm stays on LIVE, so a carried spec naming an ended leg gets its row. Observed by AC1.
- **S2** — id 71, M1, landing on unit 66. A DEFERRED spec of `lexicon wiring`'s population, flipped to OPEN after its row exists, prints no `[leg]` hit: the reopening build owes no edit to clear a red the retirement caused. Observed by AC1.
- **S3** — id 10, M2, landing on units 65 and 10. Unit 10 stays first, since unit 65 consumes `derive_version_findings`. Unit 65 S1 is a spec-time disposition, closed against S4's frozen read, and it is no pass criterion. Observed by AC2.
- **S4** — id 31, M2, landing on unit 65. Unit 65 AC1 reads `git show f4597719:tools/check-kit-versions.sh`, the pinned base, so the count is taken on a blob that exists whatever order the file left the tree. Observed by AC2.
- **S5** — id 55, M2, landing on unit 65. The observed criterion is one plant per row of unit 65's table, the arm 5c rows included, each reding `govkit.py version`, plus plants for `KIT_MANIFEST_VERSION`'s same-line marker (`:191`) and a population of zero (`:214`, `:271`), each a line of the blob at `f4597719`, as unit 65's table is keyed. Observed by AC3.
- **S6** — id 90, M2, landing on unit 65. Unit 65 S1's "stops the pass" and §5's mitigation read void, since the file is gone at the pass; the table is the disposition, and AC3's plants are what can fail. Observed by AC2.
- **S7** — id 11, M3, landing on units 66 and 10. Unit 66 follows unit 10 by design: S4 needs the legs gone, no gate runs in a pass, and `spec tokens` first runs at the close with both in. NOT OBSERVED: a statement of order, and the report judges it low.
- **S8** — id 12, M4, landing on unit 61. The census of DEPL-dShippedRelease-102 widens to the verbs `adopt` and `update` beside `apply`, the two unit 62 and DEPL-dShippedRelease-104 also refuse on, and a file outside `*.py` and `*.sh` is out by that stated rule. A shell file is read for `apply` alone, since the lander runs `update` on gov's own tree and is no harness, until DEPL-dShippedRelease-125 names the files that are none. Observed by AC4.
- **S9** — id 34, M4, landing on unit 61. The census's output is pinned per file, §4 "The census at base", and the assertion is per file, so a cut assignment reds by name. Observed by AC4.
- **S10** — id 101, M4, landing on unit 61. A spawn through a helper counts: `run(`, `run_in_gov(`, `run_govkit(`, `gov(` and the rest of §4's list, while `.get(` and `run_git(` are `CENSUS_NOT_A_SPAWN`, so `tools/check-kit-placeholders.py`'s and `tools/branch-reconcile/selftest.py`'s false hits stay out. S8's two verbs, read in a `.py` file alone, add `check_case`, `write_disposition` and `run_tool` to that set, which spawn no deployer in `tools/loop/placement.py`, `tools/memory-tree/adopt_program.py` and `tools/playbook/adopt_instructions.py`. Observed by AC4.
- **S11** — id 13, M5, landing on units 72 and 12. `admission-error` is a class of unit 12's table, the lander's exit 1 and the exit 3 of `land`: admission's exit 2, every unknown exit and no python to ask with stop there. The landing's ticket is given back, and `deploy.land`'s route holds and raises one `landing-admission` owner item for the commit, with no `transition` and no Test. Its options, `land-again` and `stop-landing`, run nothing. Observed by AC5.
- **S12** — id 68, M5, landing on units 71 and 72. Unit 71 S2's exit row keys on a gate refusal alone, so an admission failure, `admission-error`, keeps the entry and its place. `held` is not reused, since it reads the failure as exit 5 `awaiting`, which unit 72 AC2 names as red. Observed by AC5.
- **S13** — id 14, M6, landing on units 52, 70 and 1. With no first-parent merge, `read_landing_outcome` keeps the class and prints `landing_prior_tip` as `-` with `prior-underived`, exit 0, and `read_landing_pin` refuses over that value. `derive_landing_prior_tip` is a function and no verb (DEPL-dShippedRelease-52, deviation 947). It raises `PriorUnderived` where there is no merge the lander prepared and where that merge names another tip than its first parent, and any other `ValueError` is a read that failed. Observed by AC6.
- **S14** — id 102, M6, landing on units 52 and 27. `derive_landing_carries` takes `PriorUnderived` as its answer `- · prior underived`, no range read, and refuses on any other `ValueError`, so `deploy.carries` never runs `-..<sha>`. No such answer is written over a range that stands. Observed by AC6.
- **S15** — id 15, M7, landing on unit 78. `deploy items selftest` is a separate leg by `leg_factory.py new`, running `deploy_items.py --selftest`. The case `items-selftest` that unit 78 put into `deploy_fixture.py` goes, since a bar would pay for the plants twice, and the leg's ceiling is that of `deploy items` until a whole reading of it exists. Unit 78 AC7 reads the leg's row by its argv, and AC24 stands. Observed by AC7.
- **S16** — id 16, M8, landing on unit 78. Unit 78 AC18's grep is scoped to `tools skills .githooks WIRE-INTO-PROJECT.md help memory/guides memory/map/features memory/project .memory-tree.conf`. Observed by AC8.
- **S17** — id 39, M8, landing on unit 78. `memory/archive`, `memory/gotchas`, `memory/backlog` and `memory/map/generated` are excluded by name as history or renders. Observed by AC8.
- **S18** — id 56, M8, landing on units 78 and 10. The `memory/project/*` registers drain when the scripts go: `spawn-idiom-sites.txt`, `substitution-fed-loops.txt`, `testsuite-count-waivers.txt`, `unarmed-branches.txt`, and, landed since, `code-purpose-pending.txt`, `quoting-sites.txt`, `shell-role.txt` and `untouched-long-blocks.txt` each lose their `check-verdict-epoch` rows. `positional-refs.txt` loses its row keyed by `.memory-tree.conf`; its rows keyed by a frozen record, and the one of `record-kinds-legacy.txt`, stay. Observed by AC8.
- **S19** — id 73, M8, landing on unit 78. The pattern gains `epoch legs` and `kit version markers`, §4 "The residue AC8 keeps" lists what stays, the files that say the thing is gone among it, and the grep is shown red at base. Observed by AC8.
- **S20** — id 17, M9, landing on unit 78. Unit 78 AC29 grades the spawn shape: no `["bash",` argv opener and no `subprocess` call whose first element is that literal, outside the marked block. Observed by AC9.
- **S21** — id 113, M9, landing on unit 78. AC29's `git grep -c '"bash"'` half reads void, because `BASH_NAMES` in `tools/lib/resolve_bash.py` holds that literal inside the block AC29 requires. AC18's half is S16 to S19's. Observed by AC9.
- **S22** — id 18, M10, landing on unit 78. Unit 78 AC1 reads what holds at the close: `--list` prints no `[leg]` hit on any live spec, and each ended leg a live spec names holds a row. Observed by AC10.
- **S23** — id 74, M10, landing on unit 78. The held-by-name half reads on a live spec of another build, since units 1, 2, 4, 13, 14 and 15 are CLOSED by unit 78's pass and `LIVE` in `tools/check-spec-tokens.py` excludes CLOSED. Observed by AC10.
- **S24** — id 19, M11, landing on units 78 and 31. Unit 78 AC4 greps `\bfleet\b` over the six paths of unit 31 S5, so the sites of `tools/govkit/selftest.py` and `tools/codebase-map/map_lib.py`, which units 31 S5 and S7 rewrite, are read, and "the whole fleet" would match. Observed by AC11.
- **S25** — id 40, M11, landing on units 78 and 31. The kept lines are pinned here by their text, §4 "The kept fleet lines", and that list is AC4's comparand. Observed by AC11.
- **S26** — id 20, M12, landing on units 73 and 14. Unit 73 gains its S4: `pending` keeps `held · check_landing_review · pending`, `forged` replaces `unreadable field`, and unit 14 AC2's disposed plant is a planted report. Observed by AC12.
- **S27** — id 21, M13, landing on units 77 and 6. `read-current` reads per host kind, in the order unit 77 built: the digest that runs answers first, so a container replaced by hand is not hidden; then the override or env file of the last swap; then what the daemon holds, and `none` applies only when no such file exists. Systemd's read takes the `Environment` line whatever the `ActiveState`, superseding that clause of unit 6 S3, and S4 tests `ActiveState` apart. This unit wrote nothing here. Observed by AC13.
- **S28** — id 38, M13, landing on units 77 and 6. Under `host-kind = compose`, after a failed `up -d` that left the deployment down, `read-current` prints the digest in `<state-dir>/<E>.env`, and `--expect` compares that; where the old containers still run, theirs is the id. Unit 77 §4's "a failed unit prints none" reads corrected. Observed by AC13.
- **S29** — id 23, M14, landing on units 59 and 68. The records test grades the tree: `git diff --no-renames --name-only <advertised tip>...HEAD`, what HEAD adds since the commit it left the default branch at, wholly the build's records, beside DEPL-dShippedRelease-92's commit test, so a rename reads at both ends. The records are `memory/builds/<slug>/` and S55's renders. Where HEAD is a merge onto the tip this is the plain difference of the two; over a branch that moved, that difference would name every file the branch gained. Observed by AC14.
- **S30** — id 92, M14, landing on units 59 and 68. A hand-made merge carrying content over `tools/` beside a clean records commit fails the same tree read, which `rev-list --no-merges` alone never saw. So does a landing whose prepared merge minted a version or regenerated another file: it is no landing of records, and waits its turn. Observed by AC14.
- **S31** — id 32, M15, landing on unit 50. A CLOSED row does not end the exemption when the landing's `git diff --no-renames --name-only <advertised tip>...HEAD`, S29's read, holds nothing outside the memory root but `gate-legs.json` and `ceiling-evidence.txt`, each known by its name at any prefix, the ceiling raises dWellOiledMachine and dRankedPlan landed, and the `ceiling` line of the row that declares the leg, which a raise now edits (§8 F6). An empty range passes. Exit 3 stands for a CLOSED unit that wrote product. Observed by AC15.
- **S32** — id 99, M16, landing on unit 50. The one rule states its empty set: at least one row, every row DEFERRED, WONTDO or a CLOSED row by S31, and at least one DEFERRED. An empty region is no spec run, a row of the plant `spec-run-rule` with no plant of its own. Observed by AC15.
- **S33** — id 37, M17, landing on units 77, 6 and 15. The value is `release.engine.compose-systemd.<environment>.service`, read by `read_engine_values`, and no `release.env.` row holds an engine-private value. Unit 6 AC7's count reads nine, `project-dir` of unit 77 the ninth. Observed by AC16.
- **S34** — id 76, M17, landing on units 77, 6 and 15. §8 F3 gives the eighth row its grant, since unit 6 F3's covers seven and unit 15's three; the ninth is unit 77's own. Observed by AC16.
- **S35** — id 41, M18, landing on units 50 and 49. `**Build status:** WONTDO` reads `withdrawn`, the one tree fact the row names, and its other three words fall out, since `derive_status` outputs none of them. Observed by AC17.
- **S36** — id 50, M19, landing on units 50 and 69. `test_spec_run_landing` calls `unattended.sh --spec-run <slug>`, a verb over `tools/unattended/unattended.sh#check_spec_run`, whose three answers are its exits, and keeps its region read as a guard on top. A project whose `.unattended.conf` sets no `ASKS_CMD` gets exit 2, so no landing of its is a spec run's, and the reason is printed. The verb joins `VERBS_SLUG`, the header's usage lines, `PARITY_ROWS` of the driver's suite and a `usage:` anchor in `help/loop.md`, where the exemption is told, which the `docs` leg reds without. Unit 69's region read is carry-forward and stays apart, §4 says why, and an edge joins the two units. Observed by AC15.
- **S37** — id 53, M20, landing on unit 71. `check_landing_admitted` reads the head's disposed `wait-deadline` item, keyed by its `landing-turn` wait's id, which unit 71 S4's `turn-ceiling` outcome raises, and on `leave-queue` calls `write_queue_exit(slug, tree, "owner")`, the actor unit 71 S4 left unnamed, as unit 12 S3 reads `land-next`. Observed by AC18.
- **S38** — id 54, M21, landing on unit 58. Unit 58 AC3 reads S4's output: `check-wired` prints `<n> item(s) · <m> adapter row(s)`, `n` from `read_items(step="step.deploy")`, and `--check-adapters` asserts exit 0 alone. Observed by AC19.
- **S39** — id 57, M22, landing on unit 54. `run-gates adopter e2e` gains the guard `{prefix}/integrations/` beside its landed `{prefix}/run-gates/`, on its `[[exempt_leg]]` row of `tools/govkit/registry.toml`, `tools/gate-legs.json` being rendered from it, so an edit to `ci_emit.py` or `action-pins.toml` selects the leg that asserts over them. Observed by AC20.
- **S40** — id 59, M23, landing on units 75 and 27. SUPERSEDED by unit 75, deviations 1174 to 1176: `write_retrust_order` keys the `codex-retrust` row by its hooks, so a second move of them replaces it, open again, and leaves one row and one order file, the one unit 75 S2's `write_row_order` files under that `id`. The offer path spells the command from the row. This unit wrote nothing here. Observed by AC21.
- **S41** — id 110, M23, landing on units 75 and 17. SUPERSEDED by unit 75, deviation 1175: `attend` runs the command of a trust row only where its `argv` is the one gov writes. A row with any other is named and left alone, exit 1, so a tracked receipt names no command that `attend` would take. Observed by AC21.
- **S42** — id 75, M24, landing on units 51, 14 and 78. `tools/workflows/kit.toml` gains a `resolves` row for `loop`, and `--landing` with no loop kit prints `landing pin — no loop kit`, exit 2. Unit 78 S11's sweep covers units 14 and 51. Observed by AC22.
- **S43** — id 77, M25, landing on unit 62. `adopt` runs the check by DEPL-dShippedRelease-104, and §8 F2 rules it no exemption: a passing `adopt` records the `install_from` that check read. Observed by AC23.
- **S44** — id 78, M26, landing on units 58 and 4. The landing instruction moves everywhere it is written: the `## Land` section of `tools/unattended/SKILL.template.md`, the `in-place` sequence under "6. Landing" of `tools/unattended/PROTOCOL.template.md` and the `### Land` section of `tools/unattended/VERBS.template.md` read `--deploy land <slug>`, the protocol's edit byte-neutral or shorter. Observed by AC24.
- **S45** — id 79, M27, landing on units 58 and 78. `check-wired` runs on the real tree inside `deploy items selftest`, its failing case the plant `wired-row-cut`, one adapter row cut from a copy of the registry, so a later `step.deploy` item with neither a verb nor an adapter reds the bar. Observed by AC7.
- **S46** — id 80, M28, landing on unit 68. SUPERSEDED by unit 68, deviation 905, since a forced removal could take another close's tree: `run_late_records_landing` works under a lock beside its path, and takes a path it finds away only where it is a worktree of this clone on that branch, or one whose git dir is gone. Any other path, and a branch with no worktree, is refused. This unit wrote nothing here. Observed by AC25.
- **S47** — id 106, M28, landing on unit 68. The branch `records/<slug>` goes with its worktree at the end, whatever the exit, so a re-run after exit 5 or 6 meets no leftover, and unit 68 §5's VERBS edit joins this unit's §4 with `recall floor` and `recall floor arms` on §7's line. Observed by AC25.
- **S48** — id 82, M29, landing on unit 78. This unit's §4 lists the paths unit 78's estimate omits: `tools/govkit/steps/receipt_schema_5.py`, `tools/playbook/core.py`, `tools/runtime/cadence.py`, `tools/runtime/cadence_dispatch.py`, `tools/playbook/README.md` and the dossiers of S46. NOT OBSERVED: an estimate, and the dispatch's `--writes` set reads it.
- **S49** — id 97, M30, landing on units 60 and 14. A `landing-review` `WAIT_KINDS` row takes `flow.wait-ceiling` as its deadline. The wait is timed, its `on` `-`, since any field of the landing record moves that record's ref and would wake it, and the disposal closes it. Its outcome `review-ceiling` raises one `landing-review-stalled` owner item, options `re-fire` and `dispose-with-reason`, which run nothing: the item's note names the command of each. `--deploy review <slug> <sha> --refire` fires only a `pending` review, on a clock of its own. `dispose-with-reason`, DEPL-dShippedRelease-130's, writes a report with `## Verdict: BLOCKED` and the reason as its one confirmed row and disposes it. A wait that was raised is not declared again. Observed by AC26.
- **S50** — id 98, M31, landing on units 53 and 1. `set_landing_field` exits 1 only for `absent`, printing that line, 2 for a dead fetch, and 3 for a compare-and-swap lost three times or a record `read_landing` refuses. Unit 53 S3 passes only on the `absent` line. On any other non-zero the `core —` line ends `not recorded` and the item exits 2 (unit 53, deviation 872), since its exit 3 means a bar still runs and the walk would read a lost write as a wait. Observed by AC27.
- **S51** — id 100, M32, landing on units 49, 50 and 69. `read_build_rows(text)` in `tools/loop/deploy_items.py` is the one reader of `gen:build-units`, indexing Status from the row's right end, shared by units 49, 50 and 69. Observed by AC28.
- **S52** — id 103, M33, landing on unit 70. In `read_landing_outcome`'s no-record branch, after a good fetch, `--is-ancestor` exit 0 is contained and keeps its class, whatever a shallow clone cut off. Any other exit on a well-formed SHA reads `unlanded`, but in a repository `git rev-parse --is-shallow-repository` calls shallow it exits 2, since only the absence is unsure there. A value that is no full hex SHA exits 2 first. Observed by AC29.
- **S53** — id 104, M34, landing on unit 51. `--landing` refuses, exit 2 naming the class and firing no review, on a non-zero `outcome`, a `base` that resolves to no commit, or a `base` equal to `<sha>`. Observed by AC22.
- **S54** — id 105, M35, landing on units 56 and 13. `WALK_RECORD_ON_HOLD`'s pass exits the record item's non-zero exit when it fails, and 3 otherwise. A persistent exit 2 of `deploy.core`, as under `policy-file.on-missing-expansion = refuse`, also runs the record, with `core: pending`. Observed by AC30.
- **S55** — id 107, M36, landing on units 59 and 68. `RECORDS_RENDERS`, holding `LIVE.md` under the memory root the conf names, joins S29's tree read and DEPL-dShippedRelease-92's commit test, so a records commit that moves the build's `Last record` cell stays records-only under the staged memory-hygiene leg of `.githooks/pre-commit`, which renders the moved index into the commit. Observed by AC14.
- **S56** — id 108, M37, landing on units 71, 59 and 12. The exit row is written from the lander's `refused` path through `queue-exit`, beside `write_landing_outcome`, for each tree of the build still standing, so `queue-exit` takes no tree there and a refused direct `--land --slug` leaves the queue as `run_deploy_land` does. Only a landing the queue admitted leaves so. Under `land`, which names `GOV_ADMIT_MARK`, the lander leaves the row to it, since two writers of one row would write it twice. Observed by AC5.
- **S57** — id 109, M38, landing on units 75 and 27. At the pinned `codex-cli 0.139.0` no non-interactive re-trust verb exists. SUPERSEDED by unit 75 in what follows from it: the `codex-retrust` row keeps the `argv` gov writes, the plain interactive command, and `attend` runs it in front of the owner. Observed by AC21.
- **S58** — id 111, M39, landing on unit 77. `none` needs a positive empty answer from a responding daemon, a project it lists no container of or a loaded unit with no `GOV_IMAGE`, and no file of a swap. Any other failure is exit 4, with the file or without it. Replicas with differing digests exit 2 naming the service where no file names a digest, and where one does its digest is the id. The read of what runs precedes S27's file. Observed by AC13.
- **S59** — id 112, M40, landing on units 78 and 13. The `running` ceiling counts from a stamp keyed by SHA, `<common-dir>/gate-post-merge-<sha8>.started`, written once at the start beside the log, or from the start record where that names the commit. With neither here the item is raised at once, since `gate-post-merge.start` is one overwritten file and the log's mtime moves while the bar writes. The re-run of a refused bar removes the stamp first, so its clock is its own. Observed by AC31.
- **S60** — id 114, M41, landing on unit 78. Unit 78 S42's rule holds in run-gates alone: where `tools/run-gates/verdict_backends.py#read_policy_value` has no policy kit to answer, `tools/run-gates/check_currency.py#resolve_key` gives its own `POLICY_DEFAULTS` value, printing `currency — <key> reads its default` with the value and why, once a process for each key, and a key outside that table raises naming it. The integrations kit refuses without the loop kit, by deviations 1229 and 1290, so it has no such table. S64's bound is the catalogue key `currency.max-age-days`, default 14, in place of a constant. Observed by AC32.
- **S61** — id 25, L1, landing on unit 57. `baseline-red` is an inverted case: the arm passes when the inner check reports `baseline`, it runs in the default set, and its line is exempt from unit 57 AC3 by name. Observed by AC33.
- **S62** — id 26, L2, landing on units 75, 62 and 63. This unit's §4 holds `tools/govkit/kit_walk.py` and `help/offers.md` (unit 75), `help/upgrade-steps.md`, `tools/govkit/steps/receipt_schema_5.py` and `tools/govkit/selftest.py` (units 62, 63). NOT OBSERVED: an estimate.
- **S63** — id 81, L2, landing on units 69 and 68. This unit's §4 holds `tools/unattended/STOPS.template.md`, its render, and `tools/unattended/VERBS.template.md`, and its §7 owes `recall floor` and `recall floor arms`. NOT OBSERVED: an estimate.
- **S64** — id 85, L2, landing on unit 75. Unit 75 AC3 gains its `New arm:` line, §7 here, its failing case a row with another `argv` that is run. Observed by AC21.
- **S65** — id 27, L3, landing on units 59, 68 and 69. `records-landing --slug` joins `deploy_items.py`'s verbs for the lander, beside DEPL-dShippedRelease-94's `late-records`, and `carry-forward --slug` for `run_unlease`. Unit 53's `derive_core_fields` is a Python call and needs none. Observed by AC34.
- **S66** — id 42, L4, landing on unit 62. Unit 62 AC2 is spelled `update --to <untagged> --write`, asserting exit 2 and `git status --porcelain` and the receipt's bytes unchanged. DEPL-dShippedRelease-104 AC2 states the preview. Observed by AC23.
- **S67** — id 43, L5, landing on units 49 and 50. Status is read by S51's reader on units 49 and 50 too, and the plant's title holds a `|`. Observed by AC28.
- **S68** — id 44, L6, landing on unit 66. Unit 66 AC1's cost reads 465.2s on node a, the leg's row of `tools/run-gates/ceiling-evidence.txt`, under a 940-second ceiling. NOT OBSERVED: a corrected figure, recorded in §4.
- **S69** — id 45, L7, landing on unit 78. Unit 78 AC58's second half points at `help/managed-guards.md`, the page S68 writes the probe's reading to. NOT OBSERVED: a pointer between two records.
- **S70** — id 46, L8, landing on unit 71. `help/loop.md` states the exit row and the held pass-over, and unit 71 §5's user-docs line reads so. Observed by AC35.
- **S71** — id 84, L8, landing on unit 71. `help/loop.md` states `leave-queue` and what an owner's answer does. Observed by AC35.
- **S72** — id 51, L9, landing on units 49 and 50. §8 F4 weighs `tools/policy/check_policy.py#derive_landed_owners` against the generated line and keeps the line, and unit 49 F2 has since put `#derive_landed_builds` there, its one body, beside the line for a DEFERRED line over a CLOSED row alone. `parent-wontdo` asserts where the two differ, a WONTDO-only build, which unit 49 S1's demand of a CLOSED row keeps out. Units 49 §10 and 50 §10 now name that reader, so their correction is made. Observed by AC17.
- **S73** — id 58, L10, landing on units 72, 68, 53, 58, 59 and 69. `push-main self-test` and `unattended kit gate` join this unit's §7 for the arms units 72, 68, 53, 58, 59 and 69 place in them. NOT OBSERVED: a record of what the bar already runs.
- **S74** — id 60, L11, landing on units 53, 59, 60, 68, 69 and 73. §4 "The corrected reuse audits" names the seam each of units 53, 59, 60, 68, 69 and 73 extends, with a phrase of its own. NOT OBSERVED: a correction of an audit record.
- **S75** — id 61, L12, landing on units 51 and 74. The same table: unit 51 names `read_landing_pin` and `read_landing_outcome`, and unit 74 names `tools/govkit/govkit.py#classify_outcome`. NOT OBSERVED: a correction of an audit record.
- **S76** — id 62, L13, landing on units 66, 61 and 62. The same table: units 66, 61 and 62 each cite a phrase of their own behaviour, with what it ranked. NOT OBSERVED: a correction of an audit record.
- **S77** — id 63, L14, landing on units 63 and 64. Units 63's and 64's "no redactor in the tree" reads corrected: `tools/run-gates/measure_legs.py#derive_redacted` and `tools/run-gates/run-gates.sh#redact` mask `user:pass@` in leg logs, and a bare token passes them. They stay out of scope, because a receipt is a committed value and a leg log is node-local output. NOT OBSERVED: a correction of an audit record.
- **S78** — id 64, L15, landing on units 78 and 52. `derive_landing_merge(sha, root)` in `tools/loop/deploy_items.py` returns the nearest merge on the first-parent line, its parents and its subject, and with a subject given passes over the merges of another. `derive_landing_prior_tip` asks it for the nearest one the lander prepared and returns its first parent, and `read_prepared_merge` of unit 78 S30 asks it for the nearest of any subject, T, and compares T^1 with the advertised tip. Observed by AC36.
- **S79** — id 65, L16, landing on unit 78. Unit 78 §4's evidence reads four `read_policy_key()` copies, in `.githooks/pre-push`, `tools/push-main.sh`, `tools/run-gates/post-merge.sh` and `tools/unattended/unattended.sh`, and S36's verb stays: `run_deploy_core` is Python, and the lander's copy owns `GATE_POST_MERGE`. NOT OBSERVED: a corrected reason.

## 3. Non-goals (OUT)

- A finding of a higher grade: units 79 to 105.
- Rewriting an audited spec's text: M4 forbids the fold, and §4 says where each correction lives.
- The audit's left-shift items: a gate is its own unit (BUILD-METHOD M2), and no clause of this build
  names one.

### Edges

- **consumes-from** `DEPL-dShippedRelease-102` — the census of `harness_census.py`, which this unit widens, and each later harness's declaration
- **consumes-from** `DEPL-dShippedRelease-1` — the text and code the batch repairs (review ids 14, 98)
- **consumes-from** `DEPL-dShippedRelease-4` — the text and code the batch repairs (review ids 78)
- **consumes-from** `DEPL-dShippedRelease-6` — the text and code the batch repairs (review ids 21, 37, 38, 76)
- **consumes-from** `DEPL-dShippedRelease-10` — the text and code the batch repairs (review ids 10, 11, 56)
- **consumes-from** `DEPL-dShippedRelease-12` — the text and code the batch repairs (review ids 13, 108)
- **consumes-from** `DEPL-dShippedRelease-13` — the text and code the batch repairs (review ids 105, 112)
- **consumes-from** `DEPL-dShippedRelease-14` — the text and code the batch repairs (review ids 20, 75, 97)
- **consumes-from** `DEPL-dShippedRelease-15` — the text and code the batch repairs (review ids 37, 76)
- **consumes-from** `DEPL-dShippedRelease-17` — the text and code the batch repairs (review ids 110)
- **consumes-from** `DEPL-dShippedRelease-27` — the text and code the batch repairs (review ids 59, 102, 109)
- **consumes-from** `DEPL-dShippedRelease-31` — the text and code the batch repairs (review ids 19, 40)
- **consumes-from** `DEPL-dShippedRelease-49` — the text and code the batch repairs (review ids 41, 43, 51, 100)
- **consumes-from** `DEPL-dShippedRelease-50` — the text and code the batch repairs (review ids 32, 41, 43, 50, 51, 99, 100)
- **consumes-from** `DEPL-dShippedRelease-51` — the text and code the batch repairs (review ids 61, 75, 104)
- **consumes-from** `DEPL-dShippedRelease-52` — the text and code the batch repairs (review ids 14, 64, 102)
- **consumes-from** `DEPL-dShippedRelease-53` — the text and code the batch repairs (review ids 58, 60, 98)
- **consumes-from** `DEPL-dShippedRelease-54` — the text and code the batch repairs (review ids 57)
- **consumes-from** `DEPL-dShippedRelease-56` — the text and code the batch repairs (review ids 105)
- **consumes-from** `DEPL-dShippedRelease-57` — the text and code the batch repairs (review ids 25)
- **consumes-from** `DEPL-dShippedRelease-58` — the text and code the batch repairs (review ids 54, 58, 78, 79)
- **consumes-from** `DEPL-dShippedRelease-59` — the text and code the batch repairs (review ids 23, 27, 58, 60, 92, 107, 108)
- **consumes-from** `DEPL-dShippedRelease-60` — the text and code the batch repairs (review ids 60, 97)
- **consumes-from** `DEPL-dShippedRelease-61` — the text and code the batch repairs (review ids 12, 34, 62, 101)
- **consumes-from** `DEPL-dShippedRelease-62` — the text and code the batch repairs (review ids 26, 42, 62, 77)
- **consumes-from** `DEPL-dShippedRelease-63` — the text and code the batch repairs (review ids 26, 63)
- **consumes-from** `DEPL-dShippedRelease-64` — the text and code the batch repairs (review ids 63)
- **consumes-from** `DEPL-dShippedRelease-65` — the text and code the batch repairs (review ids 10, 31, 55, 90)
- **consumes-from** `DEPL-dShippedRelease-66` — the text and code the batch repairs (review ids 9, 11, 44, 62, 71)
- **consumes-from** `DEPL-dShippedRelease-68` — the text and code the batch repairs (review ids 23, 27, 58, 60, 80, 81, 92, 106, 107)
- **consumes-from** `DEPL-dShippedRelease-69` — the text and code the batch repairs (review ids 27, 50, 58, 60, 81, 100)
- **consumes-from** `DEPL-dShippedRelease-70` — the text and code the batch repairs (review ids 14, 103)
- **consumes-from** `DEPL-dShippedRelease-71` — the text and code the batch repairs (review ids 46, 53, 68, 84, 108)
- **consumes-from** `DEPL-dShippedRelease-72` — the text and code the batch repairs (review ids 13, 58, 68)
- **consumes-from** `DEPL-dShippedRelease-73` — the text and code the batch repairs (review ids 20, 60)
- **consumes-from** `DEPL-dShippedRelease-74` — the text and code the batch repairs (review ids 61)
- **consumes-from** `DEPL-dShippedRelease-75` — the text and code the batch repairs (review ids 26, 59, 85, 109, 110)
- **consumes-from** `DEPL-dShippedRelease-77` — the text and code the batch repairs (review ids 21, 37, 38, 76, 111)
- **consumes-from** `DEPL-dShippedRelease-78` — the text and code the batch repairs (review ids 15, 16, 17, 18, 19, 39, 40, 45, 56, 64, 65, 73, 74, 75, 79, 82, 112, 113, 114)
- **consumes-from** `DEPL-dShippedRelease-79` — `unfired` and the value table, which id 20's line sits beside
- **consumes-from** `DEPL-dShippedRelease-80` — the arms of `run_deploy_review`, on which id 97's `--refire` sits
- **consumes-from** `DEPL-dShippedRelease-81` — `test_parents_admit`, which S31, S32 and S36's one rule feeds
- **consumes-from** `DEPL-dShippedRelease-84` — `read_report_verdict`, which id 97's report must pass
- **consumes-from** `DEPL-dShippedRelease-85` — `derive_report_count`, which id 97's one confirmed row satisfies
- **consumes-from** `DEPL-dShippedRelease-90` — the `landing` term, which id 97's report passes by stating its range, DEPL-dShippedRelease-110 having replaced the stamp
- **consumes-from** `DEPL-dShippedRelease-92` — `test_records_commit`, beside which ids 23, 92 and 107 grade the tree
- **consumes-from** `DEPL-dShippedRelease-93` — `queue-exit`, which id 108's refused row also calls
- **consumes-from** `DEPL-dShippedRelease-94` — `late-records`, beside which id 27 adds its two verbs
- **consumes-from** `DEPL-dShippedRelease-103` — the exit row's key, on which ids 13, 68 and 108 rest
- **consumes-from** `DEPL-dShippedRelease-104` — `_cmd_adopt`'s check, which id 77 rules on
- **consumes-from** `DEPL-dShippedRelease-110` — S2, which S49's `dispose-with-reason` report must pass, so the edge naming the stamp reads this unit (round-3 id 29)
- **consumes-from** `DEPL-dShippedRelease-114` — S49's route, which reads as S3 scopes it (round-3 id 22)
- **consumes-from** `DEPL-dShippedRelease-118` — S49's owner item, the way out of this refusal (round-3 id 50)
- **consumes-from** `DEPL-dShippedRelease-119` — `CENSUS_VERBS`, which S8 widens, and the predicate AC4 reads (round-3 id 5)
- **hands-off** `DEPL-dShippedRelease-125` — the text and code which the round-3 minors batch repairs (round-3 ids 7, 9, 10, 11, 20, 24, 26, 34, 41, 44, 46, 53, 58, 62, 65, 69, 70, 71, 73)
- **consumes-from** `DEPL-dShippedRelease-130` — `render_landing_record` and the `dispose-with-reason` verb, which S49's report and option read (round-4 id 4)
- **consumes-from** `DEPL-dShippedRelease-112` — S1's `diff-review` refusal, which reaches S49's report (round-4 id 52)
- **hands-off** `DEPL-dShippedRelease-138` — the text and code the batch repairs (round-4 ids 8, 19, 34, 41, 47, 52, 67); S44's Skill line reads "`--deploy land <slug>`, or the lander `--land`. Never with a hook-bypass flag.", 46 bytes of command span where the old one held 46 (PINNED at `04fefcde5c`), so check 44 of `tools/unattended/check-unattended.sh` keeps its literal at this unit's pass
- **hands-off** `DEPL-dShippedRelease-144` — S49's `--refire`, S52's shallow rule and AC9's grep, which the batch reads (round-5 ids 17, 37, 46, 47)

## 4. Design

### Why one unit and not two

M4 admits two batches only when the minors split into two disjoint write sets by M6. They do not. A loop half and a deployer half both write `tools/gate-legs.json` (S15, S39, S45), S19's grep reads every file of both halves as an acceptance input, which M6's clause 2 excludes, and `tools/policy/catalogue.toml` takes S33 and S60. The batch builds after every other unit, so a second unit buys no concurrency.

### The rule units 50, 69 and 81 share

Report ids 32, 50 and 99 each restate `test_spec_run_landing`, and the report asks one rule. It is true when `unattended.sh --spec-run <slug>` exits 0 and `read_build_rows` gives at least one row, every row DEFERRED, WONTDO or a CLOSED row S31 admits, and at least one DEFERRED. Exit 1 and exit 2 of the verb read false, with its reason printed, and exit 2 is the answer in a project that sets no `ASKS_CMD`, since the driver's test asks the ask witness. Unit 69's `test_carry_forward_landing` stays apart, because a build run with a deferred row is carry-forward and no spec run: it asks whether a lease hands back, and this rule asks whether a landing carries product.

### The census at base

The list is the one HEAD gives, and it was first taken at the base, PINNED at `04fefcde5c` by the predicate of DEPL-dShippedRelease-119 over `apply`, `adopt` and `update`, with S10's `CENSUS_NOT_A_SPAWN`: `tools/govkit/matrix.py`, `tools/govkit/selftest.py`, `tools/govkit/upgrade_steps.py`, `tools/govkit/upgrade_walk.py`, `tools/govkit/fixtures/retired_edits.py`, `tools/govkit/fixtures/stale_edges.py` and `tools/policy/check_policy.py`, and by name the page runner `tools/govkit/docs_leg.py` (DEPL-dShippedRelease-102 F2). The two added verbs list no file `apply` does not. By the close `tools/govkit/kit_walk.py`, `tools/govkit/offer.py`, `tools/integrations/ci/ci_emit.py`, `tools/govkit/steps/receipt_schema_5.py`, `tools/govkit/codex_targets.py` and `tools/playbook/fixtures/update_report.py` stand beside them, added by later units. Each file declares `GOVKIT_INSTALL_FROM` already, so the hand-off DEPL-dShippedRelease-102 S4 names left this unit none to assign. The helpers the walk sees are `run`, `gov_run`, `fork_gov`, `run_in_gov`, `run_gk`, `run_govkit`, `run_fixture_govkit`, `run_gov`, `run_gov13`, `run_gov17`, `run_pv_govkit` and `run_ungraded_update`. The shell suite `tools/run-gates/adopt-run-gates.test.sh`, found by its `apply`, declares itself already.

### The residue AC8 keeps

At the close the grep of S16 and S19 prints the rows of `memory/project/ended-legs.txt`, the retirement record itself; `tools/govkit/registry.toml`'s `[[retired]]` row; the rows of `memory/project/positional-refs.txt` and `memory/project/record-kinds-legacy.txt` keyed by a frozen record that still names a script, which no pass may rewrite; and the comment of `tools/unattended/unattended.sh` on a diff touching only kit version markers, the words and not the leg.

Beside those it prints four files which this spec was cut without, and no other: `help/kits.md`, which tells an adopter which legs left; `skills/session-kickoff/manifest-check.sh`, whose words are the markers and not the leg; `tools/govkit/selftest.py`, which holds that no retired leg is emitted; and `memory/project/dead-path-waivers.txt`, the row that waives the retired file's name. Read at the pass commit `f172559771`, where `tools/run-gates/ceiling-evidence.txt`, listed here until rev-14, holds no such line any more. Every other line at base is rewritten or goes with its script.

### The kept fleet lines

`\bfleet\b` over unit 31 S5's six paths, PINNED at `04fefcde5c`, keeps these, each meaning the node set, and all of them in `WIRE-INTO-PROJECT.md`. The report's list was taken with `the fleet\b`, and the wider pattern adds the first two. The line of `tools/govkit/selftest.py` the report kept, on a committed non-default descriptor, means kits, and unit 31 S7 rewrites it.

| Kept line, by its text |
|---|
| `**Fleet** — every machine that works here must hold a tag` |
| `` `<gov>/<prefix>/playbook/fleet.toml` `` |
| `the node registry is generated from the fleet` |
| `### Nodes — taking the fleet's tags in an existing adopter` |
| `take the fleet's: make sure every node working here holds a fleet row` |
| `which refreshes the fleet registry` |
| `comes from the fleet registry` |
| `Take the fleet's node tags` |

### The corrected reuse audits

Each probe ran at rev-1 by the reuse lookup, since retired, and each ranked name-stem helpers, so the seam below is read from the spec's own §2 and §4 and not from the probe. At `04fefcde5c` those units' own audits cite the scouts' records, and this table still names the seam each lacks.

| Unit | Seam it extends | Behaviour phrase | Ranked |
|---|---|---|---|
| 53 | `--deploy record`, `set_landing_field` | copy a landing verdict onto a record at its write | `write`, `write_text`, `records` |
| 59 | `check_landing_admitted` | admit a records only landing ahead of the queue | `records`, `queue`, `extract_records` |
| 60 | `run_deploy_review` | read a report path from a field before firing a review | `read`, `read_text`, `before` |
| 68 | the lander's build-lease fence, `run_late_records_landing` | land a commit from a detached worktree after the tombstone | `build_commit`, `add_scratch_worktree` |
| 69 | `run_unlease`, `check_unleased` | hand a build lease back on a carry-forward landing | `build`, `build_commit`, `build_fixture` |
| 73 | `check_landing_review` | grade a close term against sources the field does not control | `note`, `field`, `terms` |
| 51 | `read_landing_pin`, `read_landing_outcome` | read the first parent tip a landing was prepared on | `read`, `read_text`, `read_conf` |
| 74 | `classify_outcome`, the `[[outcome]]` grammar | decide an install outcome from an exit code and a probe | `probe`, `classify_outcome`, `outcome_accepted` |
| 66 | the leg arm of `tools/check-spec-tokens.py` | retire a gate leg and keep older specs resolvable | `resolve`, `legs`, `leg` |
| 61 | `read_install_from`, an environment seam | declare an environment override for a test harness | `declares`, `declared_list`, `declared_scalar` |
| 62 | `_cmd_apply`'s pre-write pass | refuse an install before the first write | `write`, `before`, `write_text` |

### Supersedes

Each scope item names the unit it lands on and the sentence it restates, and unit 78's and each audited unit's text stays as written. This spec is the correction, and a unit's ledger line for a superseded criterion points here.

### Evidence

- `LIVE` in `tools/check-spec-tokens.py` excludes DEFERRED and CLOSED.
- `BASH_NAMES` in `tools/lib/resolve_bash.py` holds `"bash"` inside the block, and `tools/push-main.sh#run_post_merge` writes the per-SHA log and the one overwritten `gate-post-merge.start`.
- `.githooks/pre-commit` runs hygiene `--staged` where a `memory/` path is staged, and `memory/guides/UNATTENDED-PROTOCOL.md` measured 68373 bytes, one under its row of `tools/template-size-limits.txt`, PINNED at `04fefcde5c`.
- The spec-tokens leg's row of `tools/run-gates/ceiling-evidence.txt` holds the 465.2s reading.
- `tools/gate-legs.json` is rendered by `tools/run-gates/leg_factory.py` from the kits' `[[gate_leg]]` rows and the registry's `[[exempt_leg]]` rows, so a leg row and a `ceiling` are edited there.
- `codex --help` at `codex-cli 0.139.0` lists no hook or trust command, only `--dangerously-bypass-hook-trust`, per invocation; `codex hooks --help` falls back to the top-level help. Measured 2026-11-01 on this node, PINNED.
- `memory/map/features/` holds the claims of the legs S46 moves: `memory-tree-hygiene.md`, `govkit.md`, `lexicon.md`, `run-gates.md`.

### Inventory

| Minted | Kind | Naming cell |
|---|---|---|
| `read_build_rows`, `derive_landing_merge` | functions, `tools/loop/deploy_items.py` | `py.function`, each OK by `--suggest` at writing |
| `RECORDS_RENDERS`, `POLICY_DEFAULTS` | module constants | none |
| `admission-error`, `prior-underived`, `review-ceiling` | a landing class, an outcome word, a wait outcome | none |
| `PriorUnderived` | an exception, `tools/loop/deploy_items.py` | none |
| `landing-admission`, `landing-review-stalled`, `landing-review` | owner-item kinds, a wait kind | none |
| `deploy items selftest` | gate leg | none |
| `--spec-run`, `--refire`, `records-landing`, `carry-forward` | verbs and a flag | none |
| `release.engine.compose-systemd.<environment>.service`, `currency.max-age-days` | catalogue rows | none |

### Files touched (estimate)

As the pass commit `f172559771` holds them:

- `tools/loop/deploy_items.py`, `tools/loop/deploy_fixture.py`, `tools/loop/loop.toml`, whose land item takes the new outcome, `tools/loop/README.md`
- `tools/push-main.sh`, `tools/push-main.test.sh`, `tools/unattended/unattended.sh`, `tools/unattended/unattended.test.sh`
- `tools/unattended/SKILL.template.md`, `tools/unattended/PROTOCOL.template.md`, `tools/unattended/VERBS.template.md`
- `.claude/skills/unattended/SKILL.md`, `memory/guides/UNATTENDED-PROTOCOL.md`, `memory/guides/UNATTENDED-VERBS.md`, the renders
- `tools/runtime/waits.py`, `tools/runtime/owner_items.py`
- `tools/check-spec-tokens.py`, `tools/check-spec-tokens.test.sh`, `memory/project/ended-legs.txt`
- `tools/govkit/registry.toml`: the leg row of S15
- `tools/govkit/harness_census.py`, `tools/govkit/selftest.py`
- `tools/workflows/review_pin.py`
- `tools/policy/catalogue.toml`, `tools/policy/presets.toml`, `memory/project/unnamed-keys.txt`
- `tools/run-gates/check_currency.py`, `tools/run-gates/selftest-budgets.txt`
- `tools/gate-legs.json`, `tools/govkit/subject-pins.tsv`, and the stamp of `memory/guides/SESSION-KICKOFF.md`
- `memory/map/features/loop.md` and the generated map: `memory/map/generated/CARDS.md`, `memory/map/generated/MAP.md`, `memory/map/generated/inventories.json`, `memory/map/generated/symbols.json`
- `help/loop.md`, `help/deploy.md`, `help/landing.md`, `help/runtime.md`, `help/currency.md`, `help/reference/policy.md`

Estimated and not touched, since the items that name them stood at the pass or were superseded:

- the compose engine, `tools/integrations/engines/compose_systemd.py` and `tools/integrations/engines/compose-systemd-host.sh`; the release program, `tools/integrations/release.py` and `tools/integrations/release_fixture.py`; `tools/integrations/ci/ci_emit.py`
- `tools/unattended/STOPS.template.md` and its render `memory/guides/UNATTENDED-STOPS.md`; `tools/runtime/cadence.py`, and `tools/runtime/cadence_dispatch.py`, which the tree does not hold; `tools/playbook/core.py`, `tools/playbook/README.md`
- the steps, `tools/govkit/upgrade_steps.py`, `tools/govkit/upgrade_walk.py`, `tools/govkit/steps/receipt_schema_5.py`, and the other files of §4 "The census at base", `tools/govkit/fixtures/retired_edits.py`, `tools/govkit/fixtures/stale_edges.py`, `tools/govkit/docs_leg.py`, `tools/govkit/matrix.py`, `tools/govkit/kit_walk.py`, `tools/govkit/offer.py`, `tools/govkit/codex_targets.py`, `tools/policy/check_policy.py`; and `tools/govkit/govkit.py`
- `tools/workflows/kit.toml`, `tools/workflows/README.md`, `tools/policy/unsummarised-keys.txt`, `tools/run-gates/receipt_fields.py`, `tools/run-gates/verdict_backends.py`, `tools/run-gates/kit.toml`
- S18's registers, `memory/project/spawn-idiom-sites.txt`, `memory/project/substitution-fed-loops.txt`, `memory/project/testsuite-count-waivers.txt`, `memory/project/unarmed-branches.txt` and the five more beside them
- `memory/map/features/memory-tree-hygiene.md`, `memory/map/features/govkit.md`, `memory/map/features/lexicon.md`, `memory/map/features/run-gates.md`, `memory/map/features/row-grammar.md`, `memory/map/features/spec-tokens.md`
- `help/release.md`, `help/offers.md`, `help/upgrade-steps.md`, `help/managed-guards.md`

## 5. Production-readiness checklist

- security — S41, as unit 75 built it, keeps `attend` from running a command gov did not write, S29 and S30 grade the tree a records landing carries, and S33 keeps an engine value in its namespace; the rest add no surface.
- perf / scale — nothing here adds a read a landing feels; S52's `rev-parse` is one spawn.
- error / empty / loading states — each item names its refused state, and its criterion plants it.
- observability — each state prints the line its item names.
- risks — a batch this wide meets moved code at its pass, since every unit it lands on is built first; each item is re-read against source at the pass.
- testing — the criteria of §6 and the arms of §7.
- migration — none. Every path is either new in this build or rewritten by a unit of it, and `currency.max-age-days` is a new key with a default.
- user docs — S70, S71 and S69 name each page, and §4 lists each page the pass wrote; the rows S62 names in `help/upgrade-steps.md` and `help/offers.md` stood.

## 6. Acceptance criteria

- **AC1** — When `python tools/check-spec-tokens.py --list` runs on a fixture tree holding a DEFERRED
  spec that names a retired leg with a row, it prints no `ENDED` finding; flipped to OPEN, it prints no
  `[leg]` hit.
  Red when: a carried spec's row reds as stale, or its reopening reds the bar.
- **AC2** — When `git show` reads the script at `f4597719` and `grep -c 'kit-versions:'` counts that
  blob, it prints the row count unit 65's table lists.
  Red when: the disposition is graded on a file that is gone at the pass.
  figure: 33 is PINNED at `f4597719` by the same read.
- **AC3** — When `python tools/govkit/govkit.py version` runs on a scratch copy with the rows of unit 65's
  table broken together, one run for each set of kits that do not meet, it exits 1 with a finding of its
  own for each row, `:191`'s marker, `:214`'s and `:271`'s zero population included, by the blob's own lines.
  Red when: a row has no plant, so a check vanishes with the script.
- **AC4** — When `python harness_census.py` runs at the close, its file lines equal §4's list, a planted `update` and a planted `adopt` argv in a `.py` file each read as a harness, and with the assignment cut from `tools/govkit/matrix.py` it exits 1 naming that file.
  Red when: a helper spawn is unseen, a doc is demanded a declaration, a `get` reads as a spawn, or the lander's own `update` does.
- **AC5** — When `python deploy_items.py --fixture --plant refused-direct` runs `bash tools/push-main.sh --land --slug <slug>`
  with `admit` stubbed to exit 2, the lander exits 1 and the outcome reads `admission-error`, no
  transition is recorded and the queue ref gains no `exit` commit; the same command refused by a gate
  writes one for each tree of the build still standing, with `why` `refused`, and the queue's second build
  then exits 0 from `admit`. Under `--plant admit-crash`, `land` exits 3, its ticket is given back, its
  place is kept, and three tries on one commit raise one `landing-admission` item.
  Red when: a crash costs a re-test and a queue place, or a refused direct landing holds every build.
  fixture: `RUN_CLAIMS="on"` and the stub in a loop kit beside the lander, as unit 72 AC1 states.
- **AC6** — When `python deploy_fixture.py --case linear-history` runs, a name of the case `landing-carries`,
  on a line with no first-parent merge, `outcome <sha>` prints `landed-ungated` and `prior-underived`,
  `landing-carries` prints `- · prior underived` and exits 0, and asked over a landing whose range stands
  it prints that range; `python review_pin.py --landing <sha>` refuses over a tip `-`.
  Red when: a healthy remote reads as dead, or `deploy.carries` runs `-..<sha>`.
- **AC7** — When `python -c` loads `tools/gate-legs.json` by `json.load`, the row `deploy items selftest`
  holds `--selftest`, `deploy items` ends `deploy_fixture.py`, `--all`, whose cases hold no
  `items-selftest`, and `python deploy_items.py --fixture --plant wired-row-cut` exits 1 naming
  `item.deploy.land`, a row of that self-test beside `check-wired` over this tree.
  Red when: unit 78 AC7 and AC24 grade one argv for two commands, or `check-wired` runs in no leg.
- **AC8** — When `git grep -n -E 'govkit.py epoch|check-verdict-epoch|epoch legs|kit version markers' -- tools skills .githooks WIRE-INTO-PROJECT.md help memory/guides memory/map/features memory/project .memory-tree.conf`
  runs at the close, its files equal §4's residue; at `f4597719` it prints the first four registers of S18,
  and at `04fefcde5c` each register S18 names.
  Red when: a live reader stays stale, or the criterion demands a rewrite of frozen history.
- **AC9** — When `git grep -n -F '["bash",' -- '*deploy_items.py'` runs at the close, it prints nothing,
  and `python inline_blocks.py --check` holds the block there.
  Red when: a bare argv reaches the WSL launcher, or the criterion forbids the block it requires.
- **AC10** — When `python tools/check-spec-tokens.py --list` runs at the close, it prints no `[leg]` hit
  on a live spec, and a live spec of another build naming a retired leg is held by name.
  Red when: the criterion needs units CLOSED by the close to stay open.
- **AC11** — When `git grep -n -i -E '\bfleet\b'` runs over unit 31 S5's six paths at the close, its
  lines equal §4's table, and `the whole fleet` planted in a comment of `tools/codebase-map/map_lib.py`
  adds a line.
  Red when: the compare has no comparand, or a renamed site goes unread.
- **AC12** — When `python deploy_fixture.py --case engine-two-runs-queue` runs `--deploy close` on `pending`,
  it prints `held · check_landing_review · pending`, and on `lgtm` it prints `forged`.
  Red when: an honest `pending` reads as tampering.
- **AC13** — When `python compose_systemd.py --fixture --case restart-fails` runs under each `host-kind`,
  `read-current` prints the digest the file holds where the swap left the deployment down, and the old
  digest where the old deployment still runs, and `rollback <E> <sha> --expect <that digest>` exits 0;
  `--case daemon-down` exits 4, and `--case two-replicas` exits 2 naming the service with no file, and
  prints the file's digest with one.
  Red when: E has no id when a rollback is needed, or a dead daemon reads `none`.
- **AC14** — When `python deploy_fixture.py --case engine-records-tree` runs, a name of the case
  `engine-records`, `test_records_landing` is false for a tracked file moved into the build folder from
  outside it, and for a merge made by hand that adds a file while its commits are records alone; a records
  commit moving `memory/LIVE.md` reads true, and so does the clean merge.
  Red when: a product change passes as records, or a dated record strands the lander.
- **AC15** — When `python deploy_items.py --fixture --plant spec-run-rule` runs, a WONTDO row beside a DEFERRED
  one and a dWellOiledMachine-shaped build, a CLOSED row and a raised ceiling, exit 0 from `parents`; a
  build run with every unit deferred, an empty region and a README with no DEFERRED row each exit 3.
  Red when: the rule reads one word two ways, or passes on an empty region.
  fixture: the shaped build's raise moves a `ceiling` line of a leg's declaring row, and the same diff with
  that row's `argv` moved too exits 3. The plant's conf sets `ASKS_CMD`.
- **AC16** — When `python -c` reads `tools/policy/catalogue.toml`, no `release.env.` row holds `service`,
  and `read_engine_values` returns nine values for a fixture environment.
  Red when: an engine-private value lands in the neutral namespace.
- **AC17** — When `python deploy_items.py --fixture --plant parent-wontdo` reads a parent whose README
  reads `**Build status:** WONTDO`, it answers `withdrawn`, and the plant prints `derive_landed_owners`'
  differing answer.
  Red when: a wholly retired parent reads `held` with no route.
- **AC18** — When `python deploy_items.py --fixture --plant owner-leave` answers `leave-queue` through the
  driver's own `--mail answer`, the queue ref holds an exit row naming `owner`.
  Red when: the owner answers and a live head still blocks every landing.
- **AC19** — When `python deploy_items.py check-wired` runs, it prints `<n> item(s) · <m> adapter row(s)`,
  and `n` equals the `read_items(step="step.deploy")` count.
  Red when: a criterion compares a count its verb cannot print.
- **AC20** — When `python -c` reads the `run-gates adopter e2e` row, its guard holds
  `{prefix}/integrations/`, and a staged edit to `ci_emit.py` selects the leg.
  Red when: the edit that would break the check skips it.
- **AC21** — When `python kit_walk.py --fixture --plant attend-retrust` moves one hook twice, each move leaves
  the receipt one open row, whose command runs once and which then reads applied, and a row whose `argv` a
  person changed is named and not run, exit 1; `--plant attend-strange` names each row gov did not write and
  runs none; and `python codex_targets.py --fixture --case trust-changed` leaves one row after a second move.
  Red when: a row duplicates, or `attend` runs a command from a receipt that gov did not write.
- **AC22** — When `python review_pin.py --landing <sha>` runs with `outcome` exiting 1, with a `base` that
  resolves to nothing, with a `base` equal to `<sha>` and with no loop kit, each exits 2 naming the case
  and fires no review.
  Red when: a review pins over an unusable base, or a missing kit tracebacks.
- **AC23** — When `python receipt_schema_5.py --fixture --case update-untagged` runs
  `update --to <untagged> --write`, it exits 2, and `git status --porcelain` and the receipt's bytes are
  unchanged; a passing `adopt` records `install_from`.
  Red when: the bytes half reads green by construction.
- **AC24** — When `git grep -n -F -- '--land --slug <slug>' -- tools/unattended/SKILL.template.md tools/unattended/PROTOCOL.template.md`
  runs at the close, it prints nothing, and
  `bash tools/check-template-size.sh memory/guides/UNATTENDED-PROTOCOL.md` exits 0.
  Red when: a run following its binding instructions bypasses `run_deploy_land`.
- **AC25** — When `python deploy_fixture.py --case engine-late-close` leaves the path of a killed run, its git
  dir gone from this clone, the late landing lands and leaves neither that path nor its branch; under
  `--case engine-late-close-held` a path that is nobody's leftover, one of another clone and a branch with no
  worktree are each refused and kept, and after the lander's exit 5 or 6 its own worktree is gone.
  Red when: a safety-path close never finishes against its own leftovers, or takes another close's tree.
- **AC26** — When `python deploy_fixture.py --case review-stalled` runs, a name of the case `engine-walk`, with
  `pending` past `flow.wait-ceiling`, two sweeps raise one `landing-review-stalled` item naming both
  commands, and a second walk declares no wait and raises none; `dispose-with-reason` closes the wait and
  the term; and `--refire` fires a `pending` review once more and refuses any other, exit 2.
  Red when: a dead review holds the close with no alert, or its disposal reads `forged`.
- **AC27** — When `python deploy_fixture.py --case core-walk-unplanted` has the setter exit 1 with no `absent`
  line, `write_core_fields` answers `not recorded`, on which `run_deploy_core` exits 2, and
  `unattended.sh --deploy field <sha> core green` exits 3 where its compare-and-swap is lost three times.
  Red when: a failed write reads as `record pending` or as a bar still running, and the verdict is lost.
- **AC28** — When `python deploy_items.py --fixture --plant status-right-index` reads a row whose title
  holds `- run: |`, `read_build_rows` returns its real Status, and a grep of `gen:build-units` over
  `tools/loop/` finds no second parser.
  Red when: a pipe in a title decides a parent's state.
- **AC29** — When `python deploy_items.py --fixture --plant outcome-shallow` runs, `outcome` exits 2 in a clone
  cut above the commit, saying how to repair it, and exits 2 on a value with a letter too much; the whole
  clone reads that commit `landed-ungated`, and an id nobody holds prints `unlanded`.
  Red when: a fault reads as a class, or a killed node's unpushed merge reads as a dead probe.
- **AC30** — When `python deploy_fixture.py --case engine-core-running-record-fails` fails the record, the
  walk exits that exit, and `--case engine-core-refuse` runs the record with `core: pending`, both
  names of the case `engine-walk`.
  Red when: a failed record reads as a bar wait, or a refused core leaves no landing record.
- **AC31** — When `python deploy_fixture.py --case core-ceiling-no-log` runs, a name of the case `core-routes` as
  `core-ceiling-growing-log` is, over a later landing's start record and a log written on just now, with no
  stamp the core item exits 4 at once, with a stamp of now it exits 3, and with one past the ceiling it
  exits 4, one `core-verdict` item standing over them all.
  Red when: a bar still writing defers the ceiling, or an absent stamp gives no clock.
- **AC32** — When `python check_currency.py --fixture --plant leg` runs, a record past the default of
  `currency.max-age-days` reds, and so does one past a value the policy sets, each naming its age against
  that key; and with no policy kit `resolve_key` prints `currency — <key> reads its default` once.
  Red when: a missing kit is answered with no line, or the builder invents the bound.
- **AC33** — When `python ci_emit.py --fixture` runs on the tree, every case line but `baseline-red`
  prints `baseline 0`, and `baseline-red` passes by reading `baseline`.
  Red when: a correct build fails its own default set.
- **AC34** — When `python deploy_items.py carry-forward --slug fxLand` and `records-landing --slug fxLand` run on
  the fixtures, each exits 0 on true and 1 on false.
  Red when: a shell caller invents its own spelling of a Python test.
- **AC35** — When `grep -c leave-queue loop.md` runs at the close, it prints at least 1, and the page
  states the exit row.
  Red when: an owner meets the option with no page explaining it.
- **AC36** — When `git grep -n -e '--min-parents=2' -- '*deploy_items.py'` runs at the close, it prints one line,
  in `derive_landing_merge`; `first-parent --min-parents=2` prints none, its words being parts of a list.
  Red when: two copies of one graph walk sit in one module.

## 7. Gates

`codebase-map coverage + freshness` · `govkit selfcheck` · `kit/dogfood doc parity` · `govkit runbook parity` · `dead-path carriers (deleted files still named)` · `unattended protocol size` · `unattended kit gate` · `push-main self-test` · `build-index selftest` · `memory-hygiene self-test` · `transition-audit arms` · `straggler-guard arms` · `measure-legs selftest` · `run-gates canary` · `run-gates gov canary` · `recall floor` · `recall floor arms` · `policy fixtures` · `policy check` · `govkit selftest` · `govkit refusal join` · `govkit acceptance matrix` · `verifier fan-out self-test` · `tier2-review self-test` · `unattended-build self-test` · `review-join self-test` · `lexicon naming predicates` · `playbook render selftest` · `spec tokens (a spec's own names resolve)` · `memory hygiene` · `driver populations (verbs rowed, free-text verbs driven, conf keys defaulted)` · `scratch-guard self-test` · `spawn-guard self-test` · `runtime session-binding fixtures` · `runtime workspace fixtures` · `commit-keys selftest` · `hook destinations self-test` · `record door fixtures` · `adopt instructions selftest` · `docs` · `integrations adapters` · `integrations release` · `compose-systemd engine fixtures` · `runtime selftest` · `offer selftest` · `kit walk selftest` · `emitted ci self-test` · `run-gates adopter e2e` · `deploy items` · `deploy items selftest` · `install-from census` · `check-wiring self-test`

New arm: tools/loop/deploy_fixture.py · covers AC6 AC12 AC14 AC25 AC26 AC27 AC30 AC31 · no world of its own, since each full bar would pay for it: `CASE_NAMES` gives the names the criteria use, each running a case that stood, their failing case each item's change cut out in turn · none

New arm: tools/loop/deploy_items.py · covers AC5 AC7 AC15 AC17 AC18 AC28 AC29 AC34 · the planted rows and refs, `owner-leave` and `wired-row-cut` among them, their failing case `read_build_rows` indexing from the left · none

New arm: tools/push-main.test.sh · covers AC5 · its row 125 runs the plant `refused-direct`, its failing cases `admit` exit 2 routed to `refused`, and `refused` taken out of `write_queue_leave` · `FLOOR_ASSERTIONS`, by that row

New arm: tools/govkit/kit_walk.py · covers AC21 · `attend-retrust` of unit 75, its failing case a row with another `argv` that is run · none

New arm: tools/govkit/selftest.py · covers AC3 · `check_marker_rows`, the rows broken together in one run for each set of kits that do not meet, its failing case a row whose check is cut from `govkit.py version` · none

New arm: tools/integrations/engines/compose_systemd.py · covers AC13 · both host kinds, their failing case `none` on a failed read · none

New arm: tools/check-spec-tokens.test.sh · covers AC1 · a DEFERRED spec flipped to OPEN, its failing case the row population read from LIVE · none

## 8. Open questions

- **F1 — One batch or two (§4)?** Options: (a) one unit; (b) two, by M6. (b) has no disjoint split, since
  both halves write `tools/gate-legs.json` and S19 reads both as an acceptance input. RESOLVED (agent,
  2026-11-01, delegated): (a), rung 3. widens: none · relaxes: none
- **F2 — Does `adopt` refuse or stand exempt, S43?** Options: (a) the same check before its first write;
  (b) an exemption, since `adopt` installs nothing. (b) records `any-commit` under `release-tag`, the
  state unit 62 AC2 calls a defect. RESOLVED (agent, 2026-11-01, delegated): (a), rung 1, id 94's fix
  decides it. widens: none · relaxes: none
- **F3 — A home and a grant for the two catalogue rows, S33 and S60?** Options: (a) `service` under
  `release.engine.compose-systemd.<environment>`, and `currency.max-age-days` beside
  `currency.max-behind`; (b) `release.env.<environment>.service`, and an age read from
  `currency.max-behind`. (b) puts an engine value in the neutral family, and `max-behind` counts tags.
  RESOLVED (agent, 2026-11-01, delegated): (a), rung 3, default 14 being two of unit 3's weekly cuts.
  widens: none · relaxes: none · grants: PLAY-dClosedLoop-3 the rows
  `release.engine.compose-systemd.<environment>.service` and `currency.max-age-days`.
- **F4 — Which reader says a parent landed, S72?** Options: (a) the generated `**Build status:**` line
  with a `CLOSED` row, unit 49's; (b) `derive_landed_owners`' spec-header read through `tree_lib`. (b)
  needs the memory-tree kit at each `read_parent_state`, and reads a WONTDO-only build as landed, the
  unsafe direction for a hold. RESOLVED (agent, 2026-11-01, delegated): (a), rung 3, the difference
  asserted by `parent-wontdo`. widens: none · relaxes: none
- **F5 — What does a `dispose-with-reason` report's verdict read, S49?** Options: (a) `BLOCKED` with the
  reason as its one confirmed row; (b) `CLEAN WITH FIXES` with none. (b) says a review ran that did not.
  RESOLVED (agent, 2026-11-01, delegated): (a), rung 3, the one closed-set member that is true, its
  filed row the owner's trail. widens: none · relaxes: none
- **F6 — What of a ceiling raise does S31 admit, `tools/gate-legs.json` being rendered now?** Since
  TOOL-dWitnessedBar-11 a raise edits the `ceiling` line of the leg's declaring row, in
  `tools/govkit/registry.toml` or a kit's `kit.toml`. Options: (a) admit either file by path; (b) admit one
  whose every changed line is a `ceiling = <n>` line; (c) admit neither. (a) lets a spec run land a descriptor
  change while its parents are held, and (c) exits 3 on the landing S31 was written for. RESOLVED (agent,
  2026-12-26, delegated): (b), rung 3. widens: none · relaxes: none

## 9. Revision log

- rev-1 · 2026-11-01 · initial draft, promoted from the 79 minors, one scope item per raw id of the round-2 spec audit.
- rev-2 · 2026-11-01 · §3 · the Edges gain the mirror of each edge the round-3 spec audit's promoted units declare toward this unit (units 110, 114, 118, 119, 125); no scope, design or criterion moved. The edge naming the stamp reads DEPL-dShippedRelease-110, as report item H1 asks.
- rev-3 · 2026-11-01 · §3 · the Edges gain the mirror of each edge the round-4 spec audit's promoted units declare toward this unit (units 130, 112, 138); no scope, design or criterion moved.
- rev-4 · 2026-11-01 · §3 · the Edges gain the mirror of each edge the round-5 spec audit's promoted units declare toward this unit (units 144); no scope, design or criterion moved.
- rev-5 · 2026-12-03 · §7 · the leg line gains `driver populations (verbs rowed, free-text verbs driven, conf keys defaulted)`, `scratch-guard self-test` and `spawn-guard self-test`, whose guards Files touched's `tools/unattended/unattended.sh` and `tools/workflows/review_pin.py` trip, as the spec-token checker named it at 7c685cecc, by the brief 2026-12-03-prompt-DEPL-dShippedRelease-1-spec-tokens-brief; nothing else moved.
- rev-6 · 2026-12-26 · §2 S5, S10, S18, S21, S23, S24, S31, S36, S37, S39, S40, S44, S47, S55, S60, S68, S72, S75 and S77, §3 Edges, §4, §6 AC3, AC5, AC8, AC11, AC15, AC25 and AC34, §7, §8 F6, §10 · re-grounded on HEAD `04fefcde5c`: line citations become symbols or the text they point at, the census re-run at HEAD holds four more harnesses and the page runner, three more callees spawn no deployer, more registers name the retired scripts and two of them keep rows of frozen records, leg rows and ceilings are edited in the registry (F6), the owner's `leave-queue` rides unit 71's `turn-ceiling` item, unit 49 F2 reads the landed-build reader beside the line, exit 6 joins exit 5, a new driver verb owes a documented anchor, the kept fleet lines lose the kit sense, the Skill's sentence loses two bytes because its budget has no room, a fixture slug is one the driver admits, the leg line gains the legs the write set trips, and the retired reuse lookup gives way to the scouts' records, by the brief 2026-12-26-prompt-DEPL-dShippedRelease-1-reground-brief.
- rev-7 · 2026-12-27 · §7 · the leg line gains `integrations adapters` and `integrations release`, whose guards Files touched trips since DEPL-dShippedRelease-15's kit, as the spec-token checker named it at 25a6a4b691, by the brief 2026-12-27-prompt-DEPL-dShippedRelease-94-spec-legs-brief; nothing else moved.
- rev-8 · 2026-12-28 · §7 · the leg line gains compose-systemd engine fixtures, whose guard Files touched trips since DEPL-dShippedRelease-6's engine, as the spec-token checker named it at 738ecd3097, by the brief 2026-12-28-prompt-DEPL-dShippedRelease-77-spec-legs-brief; nothing else moved.
- rev-9 · 2026-12-28 · §7 · the leg line gains runtime selftest, whose guard Files touched trips since the merge of main, as the spec-token checker named it at 2231daf887, by the brief 2026-12-28-prompt-DEPL-dShippedRelease-138-spec-legs-brief; nothing else moved.
- rev-10 · 2026-12-29 · §7 · the leg line gains offer selftest, whose guard Files touched trips since DEPL-dShippedRelease-16's offer, as the spec-token checker named it at 0ad3e9c53d, by the brief 2026-12-29-prompt-DEPL-dShippedRelease-119-spec-legs-brief; nothing else moved.
- rev-11 · 2026-12-29 · §7 · the leg line gains kit walk selftest, whose guard Files touched trips since DEPL-dShippedRelease-17's install, as the spec-token checker named it at 73a1ff52a6, by the brief 2026-12-29-prompt-DEPL-dShippedRelease-28-spec-legs-brief; nothing else moved.
- rev-12 · 2026-12-29 · §7 · the leg line gains emitted ci self-test, whose guard Files touched trips since DEPL-dShippedRelease-8's kit folder, as the spec-token checker named it at 06a098f866, by the brief 2026-12-29-prompt-DEPL-dShippedRelease-54-spec-legs-brief; nothing else moved.
- rev-13 · 2026-12-29 · §7 · the leg line gains run-gates adopter e2e, whose guard Files touched trips since DEPL-dShippedRelease-54 widened it, as the spec-token checker named it at 172e7bb6d8, by the brief 2026-12-29-prompt-DEPL-dShippedRelease-57-spec-legs-brief; nothing else moved.
- rev-14 · 2026-12-30 · §2 S8, S10 to S15, S19, S27 to S34, S36, S40, S41, S45 to S47, S49, S50, S52, S55 to S60, S64 and S78, §4 the spec-run rule, the census, the residue, Inventory and Files touched, §5 security and user docs, §6 AC3 to AC7, AC12 to AC16, AC18, AC21, AC25 to AC27, AC29 to AC32 and AC36, §7, §10 · the built unit's deviation records folded, each checked against the pass commit `f172559771`: 2026-12-30-build-DEPL-dShippedRelease-106-deviation-1307 (the census list HEAD gives, and a shell file read for `apply` alone), 2026-12-30-build-DEPL-dShippedRelease-106-deviation-1308 (a prior tip that does not derive is an exception and no exit), 2026-12-30-build-DEPL-dShippedRelease-106-deviation-1309 (the self-test's leg takes the place of the case `items-selftest`), 2026-12-30-build-DEPL-dShippedRelease-106-deviation-1310 (four files more in the residue of the retired names; its title says five, its `After` and the grep four), 2026-12-30-build-DEPL-dShippedRelease-106-deviation-1311 (the records test reads what HEAD adds), 2026-12-30-build-DEPL-dShippedRelease-106-deviation-1312 (the rule of a spec run needs `ASKS_CMD` and knows its files by name), 2026-12-30-build-DEPL-dShippedRelease-106-deviation-1313 (unit 77's order of `read-current` and its nine values), 2026-12-30-build-DEPL-dShippedRelease-106-deviation-1314 (unit 75's trust row, whose command `attend` runs only as gov writes it), 2026-12-30-build-DEPL-dShippedRelease-106-deviation-1315 (unit 68's late landing takes away only its own leftover), 2026-12-30-build-DEPL-dShippedRelease-106-deviation-1316 (a stalled review's wait is timed and its answers run nothing), 2026-12-30-build-DEPL-dShippedRelease-106-deviation-1317 (unit 53's exit 2 for a field not written), 2026-12-30-build-DEPL-dShippedRelease-106-deviation-1318 (a shallow clone refused only where it does not find the commit), 2026-12-30-build-DEPL-dShippedRelease-106-deviation-1319 (the refused row of a landing typed by hand, and the exit 3 of `admission-error`), 2026-12-30-build-DEPL-dShippedRelease-106-deviation-1320 (the bar's own stamp, and the item at once without one), 2026-12-30-build-DEPL-dShippedRelease-106-deviation-1321 (defaults in run-gates alone), 2026-12-30-build-DEPL-dShippedRelease-106-deviation-1322 (the graph walk counted by its flag), 2026-12-30-build-DEPL-dShippedRelease-106-deviation-1323 (criteria held by cases that stood), 2026-12-30-build-DEPL-dShippedRelease-106-deviation-1324 (the files the pass touched and those it did not); the residue loses `tools/run-gates/ceiling-evidence.txt`, which the same grep no longer prints; the leg line gains the legs this unit added or widened and the one whose guard Files touched trips; by the brief 2026-12-30-prompt-DEPL-dShippedRelease-106-fold. No status and no criterion's label moved.

## 10. Reuse audit

The seams extended are named per item by the report's corrected fixes, each a seam of the unit it lands
on, and §4 "The corrected reuse audits" names the seam of each audited unit it corrects. The scouts'
records, `2026-10-30-build-DEPL-dShippedRelease-1-reuse-scout-a.md`,
`2026-10-30-build-DEPL-dShippedRelease-11-reuse-scout-b.md` and
`2026-10-30-build-DEPL-dShippedRelease-7-reuse-scout-d.md` among them, name no second home for any item, so
no existing seam fits outside the units the items land on.
Landed since and extended here: `tools/unattended/unattended.sh#check_spec_run` (S36),
`tools/run-gates/check_currency.py#resolve_key` (S60) and
`tools/policy/check_policy.py#derive_landed_builds` (S72). No item mints a seam of its own except `read_build_rows`
and `derive_landing_merge`, each replacing a respelling. The recall probe surfaced the report's items,
which this spec follows.

Recall terms used:
`python tools/memory-recall/query.py "which spec audit minors repair the landing queue records landing and the release engine" --terms "landing queue records test_records_landing exit row read_build_rows spec run check_spec_run census retrust ceiling"`
