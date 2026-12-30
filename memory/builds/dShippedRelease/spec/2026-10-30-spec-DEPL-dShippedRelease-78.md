# DEPL-dShippedRelease-78 — the round-1 spec audit's 77 minors, batched: the Readers of what unit 10 retires, the legs and rows each unit owes, honest failure states, and the observations that read the wrong thing

**Status:** INPROGRESS · rev-18 · 2026-12-30 · node d · Tier-2 · base 04fefcde · streams deployer · order 32 · advances DEPL-dShippedRelease-32

**Derived:** PLAY-dClosedLoop-2

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-10-30-build-DEPL-dShippedRelease-1-agent-ledger.md](../build/2026-10-30-build-DEPL-dShippedRelease-1-agent-ledger.md) | log | DEPL-dShippedRelease-1 DEPL-dShippedRelease-2 DEPL-dShippedRelease-3 DEPL-dShippedRelease-4 DEPL-dShippedRelease-5 DEPL-dShippedRelease-6 DEPL-dShippedRelease-7 DEPL-dShippedRelease-8 DEPL-dShippedRelease-9 DEPL-dShippedRelease-10 DEPL-dShippedRelease-11 DEPL-dShippedRelease-12 DEPL-dShippedRelease-13 DEPL-dShippedRelease-14 DEPL-dShippedRelease-15 DEPL-dShippedRelease-16 DEPL-dShippedRelease-17 DEPL-dShippedRelease-18 DEPL-dShippedRelease-19 DEPL-dShippedRelease-20 DEPL-dShippedRelease-21 DEPL-dShippedRelease-22 DEPL-dShippedRelease-23 DEPL-dShippedRelease-24 DEPL-dShippedRelease-25 DEPL-dShippedRelease-26 DEPL-dShippedRelease-27 DEPL-dShippedRelease-28 DEPL-dShippedRelease-29 DEPL-dShippedRelease-30 DEPL-dShippedRelease-31 DEPL-dShippedRelease-49 DEPL-dShippedRelease-50 DEPL-dShippedRelease-51 DEPL-dShippedRelease-52 DEPL-dShippedRelease-53 DEPL-dShippedRelease-54 DEPL-dShippedRelease-55 DEPL-dShippedRelease-56 DEPL-dShippedRelease-57 DEPL-dShippedRelease-58 DEPL-dShippedRelease-59 DEPL-dShippedRelease-60 DEPL-dShippedRelease-61 DEPL-dShippedRelease-62 DEPL-dShippedRelease-63 DEPL-dShippedRelease-64 DEPL-dShippedRelease-65 DEPL-dShippedRelease-66 DEPL-dShippedRelease-67 DEPL-dShippedRelease-68 DEPL-dShippedRelease-69 DEPL-dShippedRelease-70 DEPL-dShippedRelease-71 DEPL-dShippedRelease-72 DEPL-dShippedRelease-73 DEPL-dShippedRelease-74 DEPL-dShippedRelease-75 DEPL-dShippedRelease-76 DEPL-dShippedRelease-77 DEPL-dShippedRelease-79 DEPL-dShippedRelease-80 DEPL-dShippedRelease-81 DEPL-dShippedRelease-82 DEPL-dShippedRelease-83 DEPL-dShippedRelease-84 DEPL-dShippedRelease-85 DEPL-dShippedRelease-86 DEPL-dShippedRelease-87 DEPL-dShippedRelease-88 DEPL-dShippedRelease-89 DEPL-dShippedRelease-90 DEPL-dShippedRelease-91 DEPL-dShippedRelease-92 DEPL-dShippedRelease-93 DEPL-dShippedRelease-94 DEPL-dShippedRelease-95 DEPL-dShippedRelease-96 DEPL-dShippedRelease-97 DEPL-dShippedRelease-98 DEPL-dShippedRelease-99 DEPL-dShippedRelease-100 DEPL-dShippedRelease-101 DEPL-dShippedRelease-102 DEPL-dShippedRelease-103 DEPL-dShippedRelease-104 DEPL-dShippedRelease-105 DEPL-dShippedRelease-106 DEPL-dShippedRelease-108 DEPL-dShippedRelease-109 DEPL-dShippedRelease-110 DEPL-dShippedRelease-111 DEPL-dShippedRelease-112 DEPL-dShippedRelease-113 DEPL-dShippedRelease-114 DEPL-dShippedRelease-115 DEPL-dShippedRelease-116 DEPL-dShippedRelease-117 DEPL-dShippedRelease-118 DEPL-dShippedRelease-119 DEPL-dShippedRelease-120 DEPL-dShippedRelease-121 DEPL-dShippedRelease-122 DEPL-dShippedRelease-123 DEPL-dShippedRelease-124 DEPL-dShippedRelease-125 DEPL-dShippedRelease-126 DEPL-dShippedRelease-127 DEPL-dShippedRelease-128 DEPL-dShippedRelease-129 DEPL-dShippedRelease-130 DEPL-dShippedRelease-131 DEPL-dShippedRelease-132 DEPL-dShippedRelease-133 DEPL-dShippedRelease-134 DEPL-dShippedRelease-135 DEPL-dShippedRelease-136 DEPL-dShippedRelease-137 DEPL-dShippedRelease-138 DEPL-dShippedRelease-140 DEPL-dShippedRelease-141 DEPL-dShippedRelease-142 DEPL-dShippedRelease-143 DEPL-dShippedRelease-144 DEPL-dShippedRelease-145 DEPL-dShippedRelease-178 DEPL-dShippedRelease-179 |
| [2026-11-03-build-DEPL-dShippedRelease-78-deviation-781.md](../build/2026-11-03-build-DEPL-dShippedRelease-78-deviation-781.md) | deviation | — |
| [2026-11-03-build-DEPL-dShippedRelease-78-lease-epoch-returns.md](../build/2026-11-03-build-DEPL-dShippedRelease-78-lease-epoch-returns.md) | research | — |
| [2026-12-26-build-DEPL-dShippedRelease-1-role-metrics.tsv](../build/2026-12-26-build-DEPL-dShippedRelease-1-role-metrics.tsv) | log | DEPL-dShippedRelease-1 DEPL-dShippedRelease-2 DEPL-dShippedRelease-3 DEPL-dShippedRelease-4 DEPL-dShippedRelease-5 DEPL-dShippedRelease-6 DEPL-dShippedRelease-7 DEPL-dShippedRelease-8 DEPL-dShippedRelease-9 DEPL-dShippedRelease-10 DEPL-dShippedRelease-11 DEPL-dShippedRelease-12 DEPL-dShippedRelease-13 DEPL-dShippedRelease-14 DEPL-dShippedRelease-15 DEPL-dShippedRelease-16 DEPL-dShippedRelease-17 DEPL-dShippedRelease-18 DEPL-dShippedRelease-19 DEPL-dShippedRelease-20 DEPL-dShippedRelease-21 DEPL-dShippedRelease-22 DEPL-dShippedRelease-23 DEPL-dShippedRelease-24 DEPL-dShippedRelease-25 DEPL-dShippedRelease-26 DEPL-dShippedRelease-27 DEPL-dShippedRelease-28 DEPL-dShippedRelease-29 DEPL-dShippedRelease-30 DEPL-dShippedRelease-31 DEPL-dShippedRelease-49 DEPL-dShippedRelease-50 DEPL-dShippedRelease-51 DEPL-dShippedRelease-52 DEPL-dShippedRelease-53 DEPL-dShippedRelease-54 DEPL-dShippedRelease-55 DEPL-dShippedRelease-56 DEPL-dShippedRelease-57 DEPL-dShippedRelease-58 DEPL-dShippedRelease-59 DEPL-dShippedRelease-60 DEPL-dShippedRelease-61 DEPL-dShippedRelease-62 DEPL-dShippedRelease-63 DEPL-dShippedRelease-64 DEPL-dShippedRelease-65 DEPL-dShippedRelease-66 DEPL-dShippedRelease-67 DEPL-dShippedRelease-68 DEPL-dShippedRelease-69 DEPL-dShippedRelease-70 DEPL-dShippedRelease-71 DEPL-dShippedRelease-72 DEPL-dShippedRelease-73 DEPL-dShippedRelease-74 DEPL-dShippedRelease-75 DEPL-dShippedRelease-76 DEPL-dShippedRelease-77 DEPL-dShippedRelease-79 DEPL-dShippedRelease-80 DEPL-dShippedRelease-81 DEPL-dShippedRelease-82 DEPL-dShippedRelease-83 DEPL-dShippedRelease-84 DEPL-dShippedRelease-85 DEPL-dShippedRelease-86 DEPL-dShippedRelease-87 DEPL-dShippedRelease-88 DEPL-dShippedRelease-89 DEPL-dShippedRelease-90 DEPL-dShippedRelease-91 DEPL-dShippedRelease-92 DEPL-dShippedRelease-93 DEPL-dShippedRelease-94 DEPL-dShippedRelease-95 DEPL-dShippedRelease-96 DEPL-dShippedRelease-97 DEPL-dShippedRelease-98 DEPL-dShippedRelease-99 DEPL-dShippedRelease-100 DEPL-dShippedRelease-101 DEPL-dShippedRelease-102 DEPL-dShippedRelease-103 DEPL-dShippedRelease-104 DEPL-dShippedRelease-105 DEPL-dShippedRelease-106 DEPL-dShippedRelease-108 DEPL-dShippedRelease-109 DEPL-dShippedRelease-110 DEPL-dShippedRelease-111 DEPL-dShippedRelease-112 DEPL-dShippedRelease-113 DEPL-dShippedRelease-114 DEPL-dShippedRelease-115 DEPL-dShippedRelease-116 DEPL-dShippedRelease-117 DEPL-dShippedRelease-118 DEPL-dShippedRelease-119 DEPL-dShippedRelease-120 DEPL-dShippedRelease-121 DEPL-dShippedRelease-122 DEPL-dShippedRelease-123 DEPL-dShippedRelease-124 DEPL-dShippedRelease-125 DEPL-dShippedRelease-126 DEPL-dShippedRelease-127 DEPL-dShippedRelease-128 DEPL-dShippedRelease-129 DEPL-dShippedRelease-130 DEPL-dShippedRelease-131 DEPL-dShippedRelease-132 DEPL-dShippedRelease-133 DEPL-dShippedRelease-134 DEPL-dShippedRelease-135 DEPL-dShippedRelease-136 DEPL-dShippedRelease-137 DEPL-dShippedRelease-138 DEPL-dShippedRelease-140 DEPL-dShippedRelease-141 DEPL-dShippedRelease-142 DEPL-dShippedRelease-143 DEPL-dShippedRelease-144 DEPL-dShippedRelease-145 DEPL-dShippedRelease-178 DEPL-dShippedRelease-179 |
| [2026-12-30-build-DEPL-dShippedRelease-78-1-acceptance-ledger.md](../build/2026-12-30-build-DEPL-dShippedRelease-78-1-acceptance-ledger.md) | log | — |
| [2026-12-30-build-DEPL-dShippedRelease-78-deviation-1287.md](../build/2026-12-30-build-DEPL-dShippedRelease-78-deviation-1287.md) | deviation | — |
| [2026-12-30-build-DEPL-dShippedRelease-78-deviation-1288.md](../build/2026-12-30-build-DEPL-dShippedRelease-78-deviation-1288.md) | deviation | — |
| [2026-12-30-build-DEPL-dShippedRelease-78-deviation-1289.md](../build/2026-12-30-build-DEPL-dShippedRelease-78-deviation-1289.md) | deviation | — |
| [2026-12-30-build-DEPL-dShippedRelease-78-deviation-1290.md](../build/2026-12-30-build-DEPL-dShippedRelease-78-deviation-1290.md) | deviation | — |
| [2026-12-30-build-DEPL-dShippedRelease-78-deviation-1291.md](../build/2026-12-30-build-DEPL-dShippedRelease-78-deviation-1291.md) | deviation | — |
| [2026-12-30-build-DEPL-dShippedRelease-78-deviation-1292.md](../build/2026-12-30-build-DEPL-dShippedRelease-78-deviation-1292.md) | deviation | — |
| [2026-12-30-build-DEPL-dShippedRelease-78-deviation-1293.md](../build/2026-12-30-build-DEPL-dShippedRelease-78-deviation-1293.md) | deviation | — |
| [2026-12-30-build-DEPL-dShippedRelease-78-deviation-1294.md](../build/2026-12-30-build-DEPL-dShippedRelease-78-deviation-1294.md) | deviation | — |
| [2026-12-30-build-DEPL-dShippedRelease-78-deviation-1295.md](../build/2026-12-30-build-DEPL-dShippedRelease-78-deviation-1295.md) | deviation | — |
| [2026-12-30-build-DEPL-dShippedRelease-78-deviation-1296.md](../build/2026-12-30-build-DEPL-dShippedRelease-78-deviation-1296.md) | deviation | — |
| [2026-12-30-build-DEPL-dShippedRelease-78-deviation-1297.md](../build/2026-12-30-build-DEPL-dShippedRelease-78-deviation-1297.md) | deviation | — |
| [2026-12-30-build-DEPL-dShippedRelease-78-deviation-1298.md](../build/2026-12-30-build-DEPL-dShippedRelease-78-deviation-1298.md) | deviation | — |
| [2026-12-30-build-DEPL-dShippedRelease-78-deviation-1299.md](../build/2026-12-30-build-DEPL-dShippedRelease-78-deviation-1299.md) | deviation | — |
| [2026-12-30-build-DEPL-dShippedRelease-78-deviation-1300.md](../build/2026-12-30-build-DEPL-dShippedRelease-78-deviation-1300.md) | deviation | — |
| [2026-12-30-build-DEPL-dShippedRelease-78-deviation-1301.md](../build/2026-12-30-build-DEPL-dShippedRelease-78-deviation-1301.md) | deviation | — |
| [2026-12-30-build-DEPL-dShippedRelease-78-deviation-1302.md](../build/2026-12-30-build-DEPL-dShippedRelease-78-deviation-1302.md) | deviation | — |
| [2026-12-30-build-DEPL-dShippedRelease-78-deviation-1303.md](../build/2026-12-30-build-DEPL-dShippedRelease-78-deviation-1303.md) | deviation | — |
| [2026-12-30-build-DEPL-dShippedRelease-78-deviation-1304.md](../build/2026-12-30-build-DEPL-dShippedRelease-78-deviation-1304.md) | deviation | — |
| [2026-12-30-build-DEPL-dShippedRelease-78-deviation-1305.md](../build/2026-12-30-build-DEPL-dShippedRelease-78-deviation-1305.md) | deviation | — |
| [2026-12-30-build-DEPL-dShippedRelease-78-deviation-1306.md](../build/2026-12-30-build-DEPL-dShippedRelease-78-deviation-1306.md) | deviation | — |
| [2026-12-30-build-DEPL-dShippedRelease-78-deviation-1384.md](../build/2026-12-30-build-DEPL-dShippedRelease-78-deviation-1384.md) | deviation | — |
| [2026-12-30-build-DEPL-dShippedRelease-78-deviation-1385.md](../build/2026-12-30-build-DEPL-dShippedRelease-78-deviation-1385.md) | deviation | — |
| [2026-12-30-build-DEPL-dShippedRelease-78-deviation-1386.md](../build/2026-12-30-build-DEPL-dShippedRelease-78-deviation-1386.md) | deviation | — |
| [2026-12-30-build-DEPL-dShippedRelease-78-deviation-1387.md](../build/2026-12-30-build-DEPL-dShippedRelease-78-deviation-1387.md) | deviation | — |
| [2026-12-30-build-DEPL-dShippedRelease-78-deviation-1388.md](../build/2026-12-30-build-DEPL-dShippedRelease-78-deviation-1388.md) | deviation | — |
| [2026-12-30-build-DEPL-dShippedRelease-78-fix-round1.md](../build/2026-12-30-build-DEPL-dShippedRelease-78-fix-round1.md) | log | — |
| [2026-12-30-build-DEPL-dShippedRelease-78-triage.md](../build/2026-12-30-build-DEPL-dShippedRelease-78-triage.md) | research | — |
| [2026-12-30-build-DEPL-dShippedRelease-78-widen-70.md](../build/2026-12-30-build-DEPL-dShippedRelease-78-widen-70.md) | widen | — |
| [2026-12-30-build-DEPL-dShippedRelease-78-widen-71.md](../build/2026-12-30-build-DEPL-dShippedRelease-78-widen-71.md) | widen | — |
| [2026-12-30-build-DEPL-dShippedRelease-78-widen-83.md](../build/2026-12-30-build-DEPL-dShippedRelease-78-widen-83.md) | widen | — |
| [2026-11-03-prompt-DEPL-dShippedRelease-1-parents-crosscheck.md](../prompts/2026-11-03-prompt-DEPL-dShippedRelease-1-parents-crosscheck.md) | research | DEPL-dShippedRelease-1 DEPL-dShippedRelease-4 DEPL-dShippedRelease-5 DEPL-dShippedRelease-6 DEPL-dShippedRelease-11 DEPL-dShippedRelease-12 DEPL-dShippedRelease-15 DEPL-dShippedRelease-30 DEPL-dShippedRelease-58 DEPL-dShippedRelease-68 DEPL-dShippedRelease-69 DEPL-dShippedRelease-94 DEPL-dShippedRelease-95 DEPL-dShippedRelease-123 DEPL-dShippedRelease-125 DEPL-dShippedRelease-129 DEPL-dShippedRelease-138 DEPL-dShippedRelease-144 |
| [2026-11-03-prompt-DEPL-dShippedRelease-78-1-spec-writer.md](../prompts/2026-11-03-prompt-DEPL-dShippedRelease-78-1-spec-writer.md) | journal | — |
| [2026-11-03-prompt-DEPL-dShippedRelease-78-lease-epoch-surface.md](../prompts/2026-11-03-prompt-DEPL-dShippedRelease-78-lease-epoch-surface.md) | research | — |
| [2026-12-30-prompt-DEPL-dShippedRelease-78-1-prompt-writer.md](../prompts/2026-12-30-prompt-DEPL-dShippedRelease-78-1-prompt-writer.md) | log | — |
| [2026-12-30-prompt-DEPL-dShippedRelease-78-2-spec-writer.md](../prompts/2026-12-30-prompt-DEPL-dShippedRelease-78-2-spec-writer.md) | log | — |
| [2026-12-30-prompt-DEPL-dShippedRelease-78-3-prompt-writer.md](../prompts/2026-12-30-prompt-DEPL-dShippedRelease-78-3-prompt-writer.md) | log | — |
| [2026-12-30-prompt-DEPL-dShippedRelease-78-4-spec-writer.md](../prompts/2026-12-30-prompt-DEPL-dShippedRelease-78-4-spec-writer.md) | log | — |
| [2026-12-30-prompt-DEPL-dShippedRelease-78-build-brief.md](../prompts/2026-12-30-prompt-DEPL-dShippedRelease-78-build-brief.md) | research | — |
| [2026-12-30-prompt-DEPL-dShippedRelease-78-fix-brief.md](../prompts/2026-12-30-prompt-DEPL-dShippedRelease-78-fix-brief.md) | research | — |
| [2026-12-30-prompt-DEPL-dShippedRelease-78-fix-round2.md](../prompts/2026-12-30-prompt-DEPL-dShippedRelease-78-fix-round2.md) | research | — |
| [2026-12-30-prompt-DEPL-dShippedRelease-78-fold-2.md](../prompts/2026-12-30-prompt-DEPL-dShippedRelease-78-fold-2.md) | research | — |
| [2026-12-30-prompt-DEPL-dShippedRelease-78-fold.md](../prompts/2026-12-30-prompt-DEPL-dShippedRelease-78-fold.md) | research | — |
| [2026-10-30-review-DEPL-dShippedRelease-49-spec-audit-round1.md](../reviews/2026-10-30-review-DEPL-dShippedRelease-49-spec-audit-round1.md) | spec-audit | DEPL-dShippedRelease-65 DEPL-dShippedRelease-66 DEPL-dShippedRelease-49 DEPL-dShippedRelease-50 DEPL-dShippedRelease-70 DEPL-dShippedRelease-71 DEPL-dShippedRelease-72 DEPL-dShippedRelease-53 DEPL-dShippedRelease-56 DEPL-dShippedRelease-58 DEPL-dShippedRelease-59 DEPL-dShippedRelease-68 DEPL-dShippedRelease-69 DEPL-dShippedRelease-51 DEPL-dShippedRelease-52 DEPL-dShippedRelease-60 DEPL-dShippedRelease-73 DEPL-dShippedRelease-55 DEPL-dShippedRelease-77 DEPL-dShippedRelease-61 DEPL-dShippedRelease-62 DEPL-dShippedRelease-63 DEPL-dShippedRelease-64 DEPL-dShippedRelease-76 DEPL-dShippedRelease-75 DEPL-dShippedRelease-67 DEPL-dShippedRelease-54 DEPL-dShippedRelease-57 DEPL-dShippedRelease-74 |
| [2026-12-30-review-DEPL-dShippedRelease-1-closing-diff-review-area-a-round1.md](../reviews/2026-12-30-review-DEPL-dShippedRelease-1-closing-diff-review-area-a-round1.md) | diff-review | DEPL-dShippedRelease-1 DEPL-dShippedRelease-2 DEPL-dShippedRelease-3 DEPL-dShippedRelease-4 DEPL-dShippedRelease-5 DEPL-dShippedRelease-6 DEPL-dShippedRelease-7 DEPL-dShippedRelease-8 DEPL-dShippedRelease-9 DEPL-dShippedRelease-10 DEPL-dShippedRelease-11 DEPL-dShippedRelease-12 DEPL-dShippedRelease-13 DEPL-dShippedRelease-14 DEPL-dShippedRelease-15 DEPL-dShippedRelease-16 DEPL-dShippedRelease-17 DEPL-dShippedRelease-18 DEPL-dShippedRelease-19 DEPL-dShippedRelease-20 DEPL-dShippedRelease-21 DEPL-dShippedRelease-22 DEPL-dShippedRelease-23 DEPL-dShippedRelease-24 DEPL-dShippedRelease-25 DEPL-dShippedRelease-26 DEPL-dShippedRelease-27 DEPL-dShippedRelease-28 DEPL-dShippedRelease-29 DEPL-dShippedRelease-30 DEPL-dShippedRelease-31 DEPL-dShippedRelease-49 DEPL-dShippedRelease-50 DEPL-dShippedRelease-51 DEPL-dShippedRelease-52 DEPL-dShippedRelease-53 DEPL-dShippedRelease-54 DEPL-dShippedRelease-55 DEPL-dShippedRelease-56 DEPL-dShippedRelease-57 DEPL-dShippedRelease-58 DEPL-dShippedRelease-59 DEPL-dShippedRelease-60 DEPL-dShippedRelease-61 DEPL-dShippedRelease-62 DEPL-dShippedRelease-63 DEPL-dShippedRelease-64 DEPL-dShippedRelease-65 DEPL-dShippedRelease-66 DEPL-dShippedRelease-67 DEPL-dShippedRelease-68 DEPL-dShippedRelease-69 DEPL-dShippedRelease-70 DEPL-dShippedRelease-71 DEPL-dShippedRelease-72 DEPL-dShippedRelease-73 DEPL-dShippedRelease-74 DEPL-dShippedRelease-75 DEPL-dShippedRelease-76 DEPL-dShippedRelease-77 DEPL-dShippedRelease-79 DEPL-dShippedRelease-80 DEPL-dShippedRelease-81 DEPL-dShippedRelease-82 DEPL-dShippedRelease-83 DEPL-dShippedRelease-84 DEPL-dShippedRelease-85 DEPL-dShippedRelease-86 DEPL-dShippedRelease-87 DEPL-dShippedRelease-88 DEPL-dShippedRelease-89 DEPL-dShippedRelease-90 DEPL-dShippedRelease-91 DEPL-dShippedRelease-92 DEPL-dShippedRelease-93 DEPL-dShippedRelease-94 DEPL-dShippedRelease-95 DEPL-dShippedRelease-96 DEPL-dShippedRelease-97 DEPL-dShippedRelease-98 DEPL-dShippedRelease-99 DEPL-dShippedRelease-100 DEPL-dShippedRelease-101 DEPL-dShippedRelease-102 DEPL-dShippedRelease-103 DEPL-dShippedRelease-104 DEPL-dShippedRelease-105 DEPL-dShippedRelease-106 DEPL-dShippedRelease-108 DEPL-dShippedRelease-109 DEPL-dShippedRelease-110 DEPL-dShippedRelease-111 DEPL-dShippedRelease-112 DEPL-dShippedRelease-113 DEPL-dShippedRelease-114 DEPL-dShippedRelease-115 DEPL-dShippedRelease-116 DEPL-dShippedRelease-117 DEPL-dShippedRelease-118 DEPL-dShippedRelease-119 DEPL-dShippedRelease-120 DEPL-dShippedRelease-121 DEPL-dShippedRelease-122 DEPL-dShippedRelease-123 DEPL-dShippedRelease-124 DEPL-dShippedRelease-125 DEPL-dShippedRelease-126 DEPL-dShippedRelease-127 DEPL-dShippedRelease-128 DEPL-dShippedRelease-129 DEPL-dShippedRelease-130 DEPL-dShippedRelease-131 DEPL-dShippedRelease-132 DEPL-dShippedRelease-133 DEPL-dShippedRelease-134 DEPL-dShippedRelease-135 DEPL-dShippedRelease-136 DEPL-dShippedRelease-137 DEPL-dShippedRelease-138 DEPL-dShippedRelease-140 DEPL-dShippedRelease-141 DEPL-dShippedRelease-142 DEPL-dShippedRelease-143 DEPL-dShippedRelease-144 DEPL-dShippedRelease-145 |
| [2026-12-30-review-DEPL-dShippedRelease-1-closing-diff-review-area-b-round1.md](../reviews/2026-12-30-review-DEPL-dShippedRelease-1-closing-diff-review-area-b-round1.md) | diff-review | DEPL-dShippedRelease-1 DEPL-dShippedRelease-2 DEPL-dShippedRelease-3 DEPL-dShippedRelease-4 DEPL-dShippedRelease-5 DEPL-dShippedRelease-6 DEPL-dShippedRelease-7 DEPL-dShippedRelease-8 DEPL-dShippedRelease-9 DEPL-dShippedRelease-10 DEPL-dShippedRelease-11 DEPL-dShippedRelease-12 DEPL-dShippedRelease-13 DEPL-dShippedRelease-14 DEPL-dShippedRelease-15 DEPL-dShippedRelease-16 DEPL-dShippedRelease-17 DEPL-dShippedRelease-18 DEPL-dShippedRelease-19 DEPL-dShippedRelease-20 DEPL-dShippedRelease-21 DEPL-dShippedRelease-22 DEPL-dShippedRelease-23 DEPL-dShippedRelease-24 DEPL-dShippedRelease-25 DEPL-dShippedRelease-26 DEPL-dShippedRelease-27 DEPL-dShippedRelease-28 DEPL-dShippedRelease-29 DEPL-dShippedRelease-30 DEPL-dShippedRelease-31 DEPL-dShippedRelease-49 DEPL-dShippedRelease-50 DEPL-dShippedRelease-51 DEPL-dShippedRelease-52 DEPL-dShippedRelease-53 DEPL-dShippedRelease-54 DEPL-dShippedRelease-55 DEPL-dShippedRelease-56 DEPL-dShippedRelease-57 DEPL-dShippedRelease-58 DEPL-dShippedRelease-59 DEPL-dShippedRelease-60 DEPL-dShippedRelease-61 DEPL-dShippedRelease-62 DEPL-dShippedRelease-63 DEPL-dShippedRelease-64 DEPL-dShippedRelease-65 DEPL-dShippedRelease-66 DEPL-dShippedRelease-67 DEPL-dShippedRelease-68 DEPL-dShippedRelease-69 DEPL-dShippedRelease-70 DEPL-dShippedRelease-71 DEPL-dShippedRelease-72 DEPL-dShippedRelease-73 DEPL-dShippedRelease-74 DEPL-dShippedRelease-75 DEPL-dShippedRelease-76 DEPL-dShippedRelease-77 DEPL-dShippedRelease-79 DEPL-dShippedRelease-80 DEPL-dShippedRelease-81 DEPL-dShippedRelease-82 DEPL-dShippedRelease-83 DEPL-dShippedRelease-84 DEPL-dShippedRelease-85 DEPL-dShippedRelease-86 DEPL-dShippedRelease-87 DEPL-dShippedRelease-88 DEPL-dShippedRelease-89 DEPL-dShippedRelease-90 DEPL-dShippedRelease-91 DEPL-dShippedRelease-92 DEPL-dShippedRelease-93 DEPL-dShippedRelease-94 DEPL-dShippedRelease-95 DEPL-dShippedRelease-96 DEPL-dShippedRelease-97 DEPL-dShippedRelease-98 DEPL-dShippedRelease-99 DEPL-dShippedRelease-100 DEPL-dShippedRelease-101 DEPL-dShippedRelease-102 DEPL-dShippedRelease-103 DEPL-dShippedRelease-104 DEPL-dShippedRelease-105 DEPL-dShippedRelease-106 DEPL-dShippedRelease-108 DEPL-dShippedRelease-109 DEPL-dShippedRelease-110 DEPL-dShippedRelease-111 DEPL-dShippedRelease-112 DEPL-dShippedRelease-113 DEPL-dShippedRelease-114 DEPL-dShippedRelease-115 DEPL-dShippedRelease-116 DEPL-dShippedRelease-117 DEPL-dShippedRelease-118 DEPL-dShippedRelease-119 DEPL-dShippedRelease-120 DEPL-dShippedRelease-121 DEPL-dShippedRelease-122 DEPL-dShippedRelease-123 DEPL-dShippedRelease-124 DEPL-dShippedRelease-125 DEPL-dShippedRelease-126 DEPL-dShippedRelease-127 DEPL-dShippedRelease-128 DEPL-dShippedRelease-129 DEPL-dShippedRelease-130 DEPL-dShippedRelease-131 DEPL-dShippedRelease-132 DEPL-dShippedRelease-133 DEPL-dShippedRelease-134 DEPL-dShippedRelease-135 DEPL-dShippedRelease-136 DEPL-dShippedRelease-137 DEPL-dShippedRelease-138 DEPL-dShippedRelease-140 DEPL-dShippedRelease-141 DEPL-dShippedRelease-142 DEPL-dShippedRelease-143 DEPL-dShippedRelease-144 DEPL-dShippedRelease-145 |
| [2026-12-30-review-DEPL-dShippedRelease-1-closing-diff-review-area-c-round1.md](../reviews/2026-12-30-review-DEPL-dShippedRelease-1-closing-diff-review-area-c-round1.md) | diff-review | DEPL-dShippedRelease-1 DEPL-dShippedRelease-2 DEPL-dShippedRelease-3 DEPL-dShippedRelease-4 DEPL-dShippedRelease-5 DEPL-dShippedRelease-6 DEPL-dShippedRelease-7 DEPL-dShippedRelease-8 DEPL-dShippedRelease-9 DEPL-dShippedRelease-10 DEPL-dShippedRelease-11 DEPL-dShippedRelease-12 DEPL-dShippedRelease-13 DEPL-dShippedRelease-14 DEPL-dShippedRelease-15 DEPL-dShippedRelease-16 DEPL-dShippedRelease-17 DEPL-dShippedRelease-18 DEPL-dShippedRelease-19 DEPL-dShippedRelease-20 DEPL-dShippedRelease-21 DEPL-dShippedRelease-22 DEPL-dShippedRelease-23 DEPL-dShippedRelease-24 DEPL-dShippedRelease-25 DEPL-dShippedRelease-26 DEPL-dShippedRelease-27 DEPL-dShippedRelease-28 DEPL-dShippedRelease-29 DEPL-dShippedRelease-30 DEPL-dShippedRelease-31 DEPL-dShippedRelease-49 DEPL-dShippedRelease-50 DEPL-dShippedRelease-51 DEPL-dShippedRelease-52 DEPL-dShippedRelease-53 DEPL-dShippedRelease-54 DEPL-dShippedRelease-55 DEPL-dShippedRelease-56 DEPL-dShippedRelease-57 DEPL-dShippedRelease-58 DEPL-dShippedRelease-59 DEPL-dShippedRelease-60 DEPL-dShippedRelease-61 DEPL-dShippedRelease-62 DEPL-dShippedRelease-63 DEPL-dShippedRelease-64 DEPL-dShippedRelease-65 DEPL-dShippedRelease-66 DEPL-dShippedRelease-67 DEPL-dShippedRelease-68 DEPL-dShippedRelease-69 DEPL-dShippedRelease-70 DEPL-dShippedRelease-71 DEPL-dShippedRelease-72 DEPL-dShippedRelease-73 DEPL-dShippedRelease-74 DEPL-dShippedRelease-75 DEPL-dShippedRelease-76 DEPL-dShippedRelease-77 DEPL-dShippedRelease-79 DEPL-dShippedRelease-80 DEPL-dShippedRelease-81 DEPL-dShippedRelease-82 DEPL-dShippedRelease-83 DEPL-dShippedRelease-84 DEPL-dShippedRelease-85 DEPL-dShippedRelease-86 DEPL-dShippedRelease-87 DEPL-dShippedRelease-88 DEPL-dShippedRelease-89 DEPL-dShippedRelease-90 DEPL-dShippedRelease-91 DEPL-dShippedRelease-92 DEPL-dShippedRelease-93 DEPL-dShippedRelease-94 DEPL-dShippedRelease-95 DEPL-dShippedRelease-96 DEPL-dShippedRelease-97 DEPL-dShippedRelease-98 DEPL-dShippedRelease-99 DEPL-dShippedRelease-100 DEPL-dShippedRelease-101 DEPL-dShippedRelease-102 DEPL-dShippedRelease-103 DEPL-dShippedRelease-104 DEPL-dShippedRelease-105 DEPL-dShippedRelease-106 DEPL-dShippedRelease-108 DEPL-dShippedRelease-109 DEPL-dShippedRelease-110 DEPL-dShippedRelease-111 DEPL-dShippedRelease-112 DEPL-dShippedRelease-113 DEPL-dShippedRelease-114 DEPL-dShippedRelease-115 DEPL-dShippedRelease-116 DEPL-dShippedRelease-117 DEPL-dShippedRelease-118 DEPL-dShippedRelease-119 DEPL-dShippedRelease-120 DEPL-dShippedRelease-121 DEPL-dShippedRelease-122 DEPL-dShippedRelease-123 DEPL-dShippedRelease-124 DEPL-dShippedRelease-125 DEPL-dShippedRelease-126 DEPL-dShippedRelease-127 DEPL-dShippedRelease-128 DEPL-dShippedRelease-129 DEPL-dShippedRelease-130 DEPL-dShippedRelease-131 DEPL-dShippedRelease-132 DEPL-dShippedRelease-133 DEPL-dShippedRelease-134 DEPL-dShippedRelease-135 DEPL-dShippedRelease-136 DEPL-dShippedRelease-137 DEPL-dShippedRelease-138 DEPL-dShippedRelease-140 DEPL-dShippedRelease-141 DEPL-dShippedRelease-142 DEPL-dShippedRelease-143 DEPL-dShippedRelease-144 DEPL-dShippedRelease-145 |
| [2026-12-30-review-DEPL-dShippedRelease-22-closing-diff-review-round2.md](../reviews/2026-12-30-review-DEPL-dShippedRelease-22-closing-diff-review-round2.md) | diff-review | DEPL-dShippedRelease-22 DEPL-dShippedRelease-24 DEPL-dShippedRelease-26 DEPL-dShippedRelease-125 DEPL-dShippedRelease-144 DEPL-dShippedRelease-178 DEPL-dShippedRelease-179 |

<!-- /gen:spec-records -->

## 1. Goal

The round-1 spec audit, `reviews/2026-10-30-review-DEPL-dShippedRelease-1-spec-audit-round1.md`,
confirmed 106 findings, and DEPL-dShippedRelease-49 to -77 take its 7 blockers and 22 highs. This
unit is BUILD-METHOD M4's batch of its 68 MEDIUM and 9 LOW by raw id, one scope item per id, in
report order, M1 to M58 and then L1 to L9. They land on 26 of the 31 units, so it repairs no unit in
particular and builds last, order 32, above every unit it repairs.

Every id: M1 5, 40; M2 8, 50; M3 9; M4 10, 38, 101; M5 11; M6 12, 66; M7 13; M8 14; M9 15, 81; M10
16; M11 17; M12 18, 98; M13 20; M14 21; M15 22; M16 24, 96; M17 26; M18 31, 60, 61; M19 33; M20 34;
M21 35; M22 36; M23 37; M24 39; M25 41; M26 42; M27 47; M28 48; M29 49; M30 51; M31 52; M32 53; M33
54; M34 55; M35 59; M36 62; M37 63; M38 67; M39 68; M40 69; M41 79; M42 80; M43 83; M44 87; M45 88;
M46 89; M47 90; M48 93; M49 95; M50 97; M51 99; M52 100; M53 102; M54 103; M55 105; M56 106; M57
107; M58 108; L1 19; L2 23; L3 25; L4 32; L5 43; L6 44; L7 56; L8 64; L9 109.

## 2. Scope (IN)

- **S1** — id 5, M1, landing on units 1, 2, 4, 13, 14 and 15. Each of those units'
  `kit version markers` reads as `kit version (one check)`, the successor column of
  `ended-legs.txt`. Observed by AC1.
- **S2** — id 40, M1, the same defect on the same lists. No §7 of this build is rewritten: the row's
  `ended-on` holds them, and `--list` names each. Observed by AC1.
- **S3** — id 8, M2, landing on unit 7. `remote_probe_py` reaches its copies by one `[[inline]]` row
  in `tools/lib/kit.toml`, never a literal `PARITY_ROWS` row. Observed by AC2.
- **S4** — id 50, M2. Unit 7's AC12 reads `python inline_blocks.py --rows` for the stem, and the
  block in `tools/govkit/kit_release.py` and `tools/run-gates/check_currency.py` is held by
  `--check`. Observed by AC2.
- **S5** — id 9, M3, landing on unit 21. Arm 6c of `tools/govkit/govkit.py#selfcheck` passes a
  `[[generated]]` row with `write`, `check` and `stage` and no `path` on a not-installable entry, by
  a planted arm. Observed by AC3.
- **S6** — id 10, M4, landing on unit 31. Served there: unit 31 S5 has six paths, one
  site each, and its AC6 reads them all. Observed by AC4.
- **S7** — id 38, M4. `WIRE-INTO-PROJECT.md`'s node-sense lines are kept, and the pinned list of kept lines is what
  the check compares. The other `tools/govkit/selftest.py` site is unit 31 S7's to rename. Observed by AC4.
- **S8** — id 101, M4. Served: `tools/codebase-map/map_lib.py` holds one site at `04fefcde5c`, `the fleet`, one of the
  six, and the pattern reads it. Observed by AC4.
- **S9** — id 11, M5, landing on units 3, 7, 10, 16 and 17. `kit-schema.toml` gains `[[field]]` rows
  `command`, `upgrade`, `layer` and `optional`, derived from the tree at the pass, and its README
  states that a new top-level key owes a row. Observed by AC5.
- **S10** — id 12, M6, landing on units 3, 7, 15 and 27. Each new `resolve_kit_dir` edge from a core
  kit carries its descriptor's `optional` row (part, point, fallback). Unit 15's AC3 runs the layer
  check, not an import grep. Observed by AC6.
- **S11** — id 66, M6, landing on units 5, 22, 24 and 26. Each such edge carries a `resolves` row,
  with the descriptor named. `kit conformance` is named in prose here and not on §7's line until it
  exists. Observed by AC6.
- **S12** — id 13, M7, landing on units 7, 11, 12, 16, 17, 19, 22 and 26. What is left is the
  plants of units 11 and 12, which no leg runs: the leg `deploy items` also runs `deploy_items.py --selftest`. S34 holds
  that leg's argv at `deploy_fixture.py`, `--all`, so a case of that fixture, `items-selftest`, starts the program and
  fails on its non-zero exit, inside `CASE_BOUND_S` and the leg's ceiling. The program's own `--selftest` runs each distinct
  plant once, in a process of its own, a few at a time, by `run_plants`, since one after another they outlast the bound; the
  time of the whole run, and so the leg's, is owed at the close. The rest is served: the legs `offer selftest`,
  `kit walk selftest` and `tracker mirror selftest` stand, by units 16, 17 and 22, and units 7, 19 and 26 run their
  fixtures on legs of their own, `currency (releases behind gov)`, `ci import fixtures` and `platform matrix`.
  Observed by AC7.
- **S13** — id 14, M8, landing on unit 27. `run_deploy_items` calls the `carries` write after
  `deploy.record`, so a real landing's `carries` is written. Observed by AC8.
- **S14** — id 15, M9, landing on units 1 and 12. Unit 1 S2 writes a record only for `landed-gated`,
  `landed-ungated` and `nothing-pushed`, an allow-list, and exits 1 naming any other class. Observed
  by AC9.
- **S15** — id 81, M9. `held` and `unlanded` are refused by that list, so S7's `already recorded`
  cannot pin a bad record. Observed by AC9.
- **S16** — id 16, M10, landing on units 7 and 16. Unit 7's AC13 is read at this unit's pass, after
  unit 16 lands `item.kits.offer`, and its ledger line says so. Observed by AC10.
- **S17** — id 17, M11, landing on units 17, 20 and 28. The two `adopt` rows of `KIT_HOOKS` are told apart by their ids,
  `adopt.census` and `adopt.declarations` under `hook/`, by unit 17's deviation 1167; the order file and the receipt's row key
  on that id. Observed by AC11.
- **S18** — id 18, M12, landing on unit 17. `attend` takes the attended step off the receipt's `steps`, as unit 17 S5
  states, never off `orders`, and reads its witness first: a holding witness sets it `applied`. Observed by AC12.
- **S19** — id 98, M12. A step whose command is a recipe says so by its exit: its `up` and its `down` print what a person
  runs and exit 3, `tools/govkit/upgrade_steps.py#RECIPE_EXIT`. `attend` stops the walk there as `attended`, with no owner
  item and the step's `steps` row as it stood, never `step-failed`. Observed by AC12.
- **S20** — id 20, M13, landing on units 10, 15 and 21. `core.py new tool-kit` states `--purpose` as
  required, and each spelled command carries it. Observed by AC13.
- **S21** — id 21, M14, landing on unit 12. The `landing-turn` wait is one row, `on` the landing
  ticket's ref (unit 12 S9), and its dead-holder case is planted. Observed by AC14.
- **S22** — id 22, M15, landing on units 4 and 5. `run_deploy_close` derives the outcome from
  `read_hold_answers` when `closes` is `after-release-verifies`; `--release-outcome` stays an
  override. Observed by AC15.
- **S23** — id 24, M16, landing on unit 6. `tools/integrations/release.py` joins its write set. The
  key as a call's first argument is served by unit 6 S5.
  Observed by AC16.
- **S24** — id 96, M16, landing on units 6 and 15. A dotted name is taken and not refused: each of its keys is read with the
  name quoted, by `tools/integrations/release.py#read_environment_value` and by the compose engine's `render_environment`,
  as those units built it. Observed by AC16.
- **S25** — id 26, M17, landing on unit 27. The `commits.squash` read lives once, the literal in
  `tools/push-main.sh`, passed to `check_squash_landing` as a value, and a lander with no loop kit
  prints the `no loop kit` line. Observed by AC17.
- **S26** — id 31, M18, landing on unit 10. Served by unit 10 S8's Readers:
  `memory/guides/SESSION-KICKOFF.md` and `skills/session-kickoff/manifest-check.sh` name `govkit.py version`; no
  alias of the old verb ships. Observed by AC18.
- **S27** — id 60, M18. `tools/run-gates/selftest-budgets.txt` and
  `memory/map/features/row-grammar.md` hold no name unit 10 ended, the first by unit 10 S9's
  Readers. Observed by AC18.
- **S28** — id 61, M18. `tools/push-main.sh`'s head comment, whose sentence on the epoch legs unit 10 S11 leaves, names
  the successor. Unit 10 S8 and S10 carry `WIRE-INTO-PROJECT.md` and `help/roles.md`, and
  `tools/unattended/unattended.sh` names no ended leg at `04fefcde5c`. Observed by AC18.
- **S29** — id 33, M19, landing on units 10 and 21. Govkit keeps its file row, and the rule's exemption of
  `installable = false` is stated by unit 21 S2; the planted arm is left. Observed by AC19.
- **S30** — id 34, M20, landing on unit 4. `deploy.current` finds T as `check_prepared_merge` does. Under `prepared-merge` it
  is stale, before any verdict is asked, where T^1 is not the advertised tip or a commit above T moves a file outside the
  memory root, by `tools/loop/deploy_items.py#derive_merge_stale`; else the verdict is read for T's tree. Observed by AC20.
- **S31** — id 35, M21, landing on unit 12. The second-node prior tip is `derive_landing_prior_tip`
  (DEPL-dShippedRelease-52), and unit 12's AC10 reads it on a stacked close. Observed by AC21.
- **S32** — id 36, M22, landing on units 7 and 16. The helper spelling is `!` then both paths
  through `shlex.quote(Path(p).as_posix())`. Observed by AC22.
- **S33** — id 37, M23, landing on unit 9. Parity compares CR-stripped, and the write keeps the
  file's existing line ending. Observed by AC23.
- **S34** — id 39, M24, landing on unit 1. AC9 reads the manifest by `json.load`, asserting the
  `deploy items` row's argv ends `deploy_fixture.py`, `--all`. Observed by AC24.
- **S35** — id 41, M25, landing on unit 13. The `running` ceiling counts from the mtime of the
  per-SHA log `tools/push-main.sh#run_post_merge` writes, so a later landing cannot end the clock. Observed by
  AC25.
- **S36** — id 42, M26, landing on unit 13. `run_deploy_core` reads `GATE_POST_MERGE` at the landed commit through the
  driver's own copy of `read_policy_key`, `tools/loop/deploy_items.py#READ_POLICY_KEY_SH`, as unit 13 left it. The four
  shell copies are one text, so no fifth is made and the lander gains no verb. Observed by AC26.
- **S37** — id 47, M27, landing on unit 10. `kit_wiring.py` runs each row through
  `regen.run_command(argv, root, bound)` under `GATE_REGEN_BOUND`, and defines `read_check_rows`.
  Observed by AC27.
- **S38** — id 48, M28, landing on unit 26. `platform_matrix.py` carries `resolve_bash_py` inline
  and resolves a `bash` launch through it. Observed by AC28.
- **S39** — id 49, M29, landing on units 12 and 13. Every shell spawn of `deploy_items.py` resolves
  bash through the block the loop kit carries, the module holding the marker. Observed by AC29.
- **S40** — id 51, M30, landing on units 19 and 26. `read_job_conclusion` stands as unit 19 built it, by its deviation 1246,
  and delegates nothing: it reads a matrix whole, the next run where one skipped the job, and the scheduled runs of the
  commit's own file, each of which `read_remote_verdict` would lose. A run with no `head_sha` is none. Observed by AC30.
- **S41** — id 52, M31, landing on unit 26. `tools/run-gates/remote_verdict.py#read_remote_verdict` takes
  workflow, job and step from its `backend` row, landed; left is the caller's pin scope. Observed by AC31.
- **S42** — id 53, M32, landing on units 7, 8, 15, 22 and 26. The integrations kit defines no policy reader: it calls the
  loop kit's `read_policy_value`, by deviations 1229 and 1263, and refuses where that kit is absent. The run-gates kit has
  two, each with its own question: `read_policy_value` of `tools/run-gates/verdict_backends.py` for the landed value, and
  `tools/run-gates/verdict_flow.py#read_policy_at` for a commit that is not landed. Observed by AC32.
- **S43** — id 54, M33, landing on units 10 and 26. `kit_factory.py --floor` prints the floor, and
  `ci_emit.py` reaches it through `resolve_kit_dir`. Observed by AC33.
- **S44** — id 55, M34, landing on units 15 and 22. `tools/runtime/cadence.py#run_cadence_row` itself resolves the kit of a
  row, one a project adds among them, before it takes a lease, and prints `not installed` where that kit is absent, by unit
  15's deviation 924. No dispatcher stands for a row. Observed by AC34.
- **S45** — id 59, M35, landing on units 9, 10, 15 and 21. `PROBLEM_PIN` reads the registry's count
  at the pass or each unanchored entry holds a `runbook_exempt` row, and unit 9 reads from that
  value to 0. Observed by AC35.
- **S46** — id 62, M36, landing on units 1, 6, 7, 8, 10, 15, 19 and 26. Each leg a unit mints or
  ends has its owning dossier's claim moved, `memory/map/baseline.toml` included. Observed by AC36.
- **S47** — id 63, M37, landing on units 1, 6, 7, 8, 15, 19 and 26. `tools/govkit/subject-pins.tsv`
  holds a row per new leg, by `govkit.py selfcheck --write`. Observed by AC37.
- **S48** — id 67, M38, landing on units 10 and 21. The dispatch of those units read the enumerated
  `kit.toml` paths, and this unit's ledger names them; each tripped narrow-guard leg ran at the
  close. Observed by AC38.
- **S49** — id 68, M39, landing on unit 3. Unit 3 S7 makes the SessionStart entry a hook pack behind the dispatcher. Gov's
  own row for `tools/runtime/session-tick.sh`, `session-tick`, stands in `.claude/hook-packs.json`, written by
  `settings-merge.py` in this unit's pass: from its merge on, a session that starts in a checkout of this tree runs the
  cadence tick. Observed by AC39.
- **S50** — id 69, M40, landing on units 3, 7 and 31. `record_kinds.py --write` renders
  `tools/memory-tree/HYGIENE.template.md`, and `memory/HYGIENE.md` from it, for their kinds.
  Observed by AC40.
- **S51** — id 79, M41, landing on units 4 and 12. Closed by DEPL-dShippedRelease-59 S2; this item
  re-reads it for a direct `--land --slug`. Observed by AC41.
- **S52** — id 80, M42, landing on units 1 and 12. A write never replaces `landed-gated` or
  `landed-ungated` for one SHA, and `nothing-pushed` keeps the prior tip it finds. The class a later run found is added to
  that record as one line, `again`, and `land` routes that run by it. Observed by AC42.
- **S53** — id 83, M43, landing on unit 14. Closed by DEPL-dShippedRelease-60 S1; this item re-reads
  the `pending` arm on a re-walk. Observed by AC43.
- **S54** — id 87, M44, landing on unit 16. A symbolic link of the adopter's tree is checked out as a file that holds its
  text, by `tools/govkit/offer.py#CLONE_CONFIG` and unit 16's deviation 1147, so no write leaves the clone: the update ends
  short and reads `undeliverable`. Observed by AC44.
- **S55** — id 88, M45, landing on unit 16. A probe's refusal counts only from a remote that still
  answers; auth or transport failure and a probe ref left on the remote are `undeliverable`, the ref
  named on the order. Observed by AC45.
- **S56** — id 89, M46, landing on unit 16. The disposition gains exit 2, a signal and a timeout,
  each `undeliverable`; an existing `gov/update-<release>` is known by its trailer, by unit 16's deviation 1144, and reports
  `already offered`; the `order` row resets what `update --write` staged. Observed by AC46.
- **S57** — id 90, M47, landing on unit 16. The census grades each spawn of a `refuse` function, in the function that starts
  it: it stands behind an `if` that asks the mode and leaves, or in the other arm of one, by
  `tools/govkit/offer.py#test_guarded`. A question whose answer decides nothing guards nothing. Observed by AC47.
- **S58** — id 93, M48, landing on unit 25. An empty local tag list consults the remote when one
  resolves and `GOVKIT_NO_REMOTE_PROBE` is unset; tags there refuse naming the fetch, and a dead
  remote prints that the list was unverified. Observed by AC48.
- **S59** — id 95, M49, landing on unit 15. Exit 3 re-reads the epoch of unit 15 S6's run lease by
  TOOL-dPlacedRequest-34 S22's read-only `unattended.sh --lease status run release <E>`, its sixth TAB
  field: the same field of the same verb DEPL-dShippedRelease-138 S48's `read_lease_epoch` reads for
  `build <slug>` alone, and S48 is not widened. `lease — none · <tail>` reads as not the holder. Still
  the holder ends the pass and releases the lease, by `tools/integrations/release.py#run_stale_drop`, and the next tick of any
  session picks over what stands there; no item is raised. Any engine exit outside the table is
  unreachable. Observed by AC49.
- **S60** — id 97, M50, landing on units 16 and 29. A child process of gov's own renderer computes the composition report,
  under the update's isolation and at the adopter's own tool root, by `tools/govkit/offer.py#read_offer_composition`. It
  reads the target's tree as data, with gov's change records beside the adopter's, since no kit ships them. The order
  carries the report; one that does not read is one line of the order and stops no offer. Observed by AC50.
- **S61** — id 99, M51, landing on unit 26. The row whose `uname` names this host is the running bar, and `launch` applies
  to other rows. Under `bar`, `verify` reads this host's platform off `gate-verdict/<tree>`, which the runner writes as its
  full bar ends, and off a filed record where there is none, by `tools/run-gates/platform_matrix.py#derive_own_state`. The
  leg writes nothing and exits 0 for that platform. Observed by AC51.
- **S62** — id 100, M52, landing on unit 31. `register` grades key, name, branch and remote and escapes the TOML row. A
  refused key, name or branch is named; a refused remote is named by its flag, since it may hold what must not be printed.
  Another remote for a registered key is taken under `--move-remote` alone. Observed by AC52.
- **S63** — id 102, M53, landing on unit 3. `kits.cut` leaves a `refused` record out of the notes and says so in a line, as
  unit 3 built it, since any push grant can write one and a refusal would let it stop every release. It fetches the
  tip first, leaves no local tag after a failed push, and takes the witness from the remote.
  Observed by AC53.
- **S64** — id 103, M54, landing on units 7 and 16. A currency record older than a stated bound reds
  naming its age, and the fetch and the clone carry a timeout reading `unverified` or
  `undeliverable`. Observed by AC54.
- **S65** — id 105, M55, landing on unit 4. `deploy.current` adds exit 2, with no
  `comparison` record, for a verdict that reads `HELD`, `NONE` or `DEAD PROBE`: the line names the word, and for `NONE` it
  says to run the bar. Observed by AC55.
- **S66** — id 106, M56, landing on units 1 and 12. The race fixtures hold the first process on a
  sentinel inside a stub push, and assert overlap from the writes. Observed by AC56.
- **S67** — id 107, M57, landing on unit 19. All rows for a job at a SHA must read `success` for
  GREEN, a `skipped` one left out first; any other conclusion is `RED`, in-progress is `NONE`, and where every row is
  skipped the job did not run there and the walk goes on. S3 reads each line and `&&` part of `run`. Observed by AC57.
- **S68** — id 108, M58, landing on unit 24. `help/managed-guards.md` states what a managed hook
  runs from a repository, its dispatcher over the joined pack tables (unit 24 F6), with the probe's reading at the pinned harness version. Observed by AC58.
- **S69** — id 19, L1, landing on units 9 and 21. Both figures read as derived at the pass, no typed
  total. Observed by AC59.
- **S70** — id 23, L2, landing on unit 15. One line,
  `release — <E> · stale · compare-and-swap refused`, is the one AC5 reads, and S10's rollback
  prints the same, both by S59's `run_stale_drop`. Observed by AC60.
- **S71** — id 25, L3, landing on unit 26. `tools/run-gates/remote_verdict.py` is in this unit's
  write set for S41. Observed by AC31.
- **S72** — id 32, L4, landing on unit 10. Served by unit 10 S11: both skips of
  `tools/push-main.sh#run_minter` name the version check. Observed by AC18.
- **S73** — id 43, L5, landing on unit 17. The printed recipe holds `--record-as <unit-id>`.
  Observed by AC61.
- **S74** — id 44, L6, landing on unit 12. The outcome directory is never pruned, and unit 12's
  Migration sentence is read so: it grows by one small file per SHA attempted. NOT OBSERVED: a stated
  non-behaviour, and `help/loop.md` says it.
- **S75** — id 56, L7, landing on unit 10. AC11's ledger line reads `prints nothing`. Observed by
  AC18.
- **S76** — id 64, L8, landing on unit 31. The `UNDECLARED_WRITE_BUDGET` row of
  `tools/unattended/PROTOCOL.template.md` is rewritten byte-neutral or shorter: one byte is free, PINNED at `04fefcde5c`. Observed by AC62.
- **S77** — id 109, L9, landing on unit 28. The hash of a ruled value stands on the ruling's Subject: the key, `@` and the
  hash of what the source says there, by `tools/playbook/adopt_declarations.py#derive_subject`, so a changed value proposes
  the key again. A term of the run conf has no hash, since the key is the term, and a Subject with none holds for every
  value. `DIRECTIVES_EXTRA_TABLE` is an input, and no count of inputs is stated. Observed by AC63.

## 3. Non-goals (OUT)

- A finding of a higher grade: units 49 to 77.
- Rewriting a spec's text: M4 forbids the fold, and §4 says where a correction lives.
- The audit's left-shift items: a gate is its own unit (BUILD-METHOD M2), and no clause of this
  build names one.

### Edges

- **consumes-from** `DEPL-dShippedRelease-1` — the record writer, AC5 and AC9 (review ids 5, 15, 39, 40, 62, 63, 80, 81, 106)
- **consumes-from** `DEPL-dShippedRelease-2` — its §7 list (review ids 5, 40)
- **consumes-from** `DEPL-dShippedRelease-3` — S2, S4, S5, S7 and its descriptor (review ids 12, 66, 68, 69, 102)
- **consumes-from** `DEPL-dShippedRelease-4` — `deploy.current` and `run_deploy_close` (review ids 5, 22, 34, 40, 79, 105)
- **consumes-from** `DEPL-dShippedRelease-5` — the close's outcome and its descriptor row (review ids 22, 66)
- **consumes-from** `DEPL-dShippedRelease-6` — S5, S7 and its write set (review ids 24, 62, 63, 96)
- **consumes-from** `DEPL-dShippedRelease-7` — the inline block, the helper's spelling, currency's bound and its rows (review ids 8, 12, 16, 36, 50, 53, 62, 63, 69, 103)
- **consumes-from** `DEPL-dShippedRelease-8` — its policy adapter and leg rows (review ids 53, 62, 63)
- **consumes-from** `DEPL-dShippedRelease-9` — parity's line ending and its figure (review ids 19, 37, 59)
- **consumes-from** `DEPL-dShippedRelease-10` — the Readers, the wiring runner and the schema (review ids 5, 11, 20, 31, 32, 33, 40, 47, 54, 56, 59, 60, 61, 62, 67)
- **consumes-from** `DEPL-dShippedRelease-12` — the turn, the classes and the race fixtures (review ids 21, 35, 44, 49, 79, 80, 106)
- **consumes-from** `DEPL-dShippedRelease-13` — the ceiling's clock, the key's read and shell spawns (review ids 41, 42, 49)
- **consumes-from** `DEPL-dShippedRelease-14` — the re-walk (review ids 83)
- **consumes-from** `DEPL-dShippedRelease-15` — S1, S4, S8, AC5 and its row (review ids 12, 20, 23, 53, 55, 59, 62, 63, 95, 96)
- **consumes-from** `DEPL-dShippedRelease-16` — the offer's helper, disposition, probe and census (review ids 11, 22, 36, 87, 88, 89, 90, 97, 103)
- **consumes-from** `DEPL-dShippedRelease-17` — `attend`, the recipe and its hooks (review ids 11, 17, 18, 43, 98)
- **consumes-from** `DEPL-dShippedRelease-19` — the job reader and its leg (review ids 13, 51, 62, 63, 107)
- **consumes-from** `DEPL-dShippedRelease-21` — arm 6c, the factory flag and the figures (review ids 9, 19, 20, 33, 59, 67)
- **consumes-from** `DEPL-dShippedRelease-22` — the cadence row and its adapter (review ids 13, 53, 55, 66)
- **consumes-from** `DEPL-dShippedRelease-24` — the managed target's pricing and its descriptor (review ids 66, 108)
- **consumes-from** `DEPL-dShippedRelease-25` — the empty tag list (review ids 93)
- **consumes-from** `DEPL-dShippedRelease-26` — the reader's parameter set, its shell and `bar` (review ids 13, 25, 48, 51, 52, 53, 54, 62, 63, 66, 99)
- **consumes-from** `DEPL-dShippedRelease-27` — `carries`' caller and the squash read (review ids 12, 14, 26, 66)
- **consumes-from** `DEPL-dShippedRelease-28` — the inputs and the ruling's key (review ids 17, 109)
- **consumes-from** `DEPL-dShippedRelease-29` — the offered report (review ids 97)
- **consumes-from** `DEPL-dShippedRelease-31` — AC6, `register`, the kinds and the protocol line (review ids 10, 38, 64, 69, 100, 101)
- **consumes-from** `DEPL-dShippedRelease-52` — `derive_landing_prior_tip`, read for review id 35 (review ids 35)
- **consumes-from** `DEPL-dShippedRelease-59` — the admission rule, read for review id 79 (review ids 79)
- **consumes-from** `DEPL-dShippedRelease-60` — the re-walk rule, read for review id 83 (review ids 83)
- **consumes-from** `DEPL-dShippedRelease-66` — `ended-legs.txt`, read for review ids 5 and 40 (review ids 5, 40)
- **consumes-from** `DEPL-dShippedRelease-70` — `unlanded`, read for review ids 15, 35 and 81 (review ids 15, 35, 81)
- **hands-off** `DEPL-dShippedRelease-106` — the text and code which the round-2 minors batch repairs (review ids 15, 16, 17, 18, 19, 39, 40, 45, 56, 64, 65, 73, 74, 75, 79, 82, 112, 113, 114)
- **hands-off** `DEPL-dShippedRelease-144` — S39's block, which the batch widens to the fixture (round-5 id 17)

## 4. Design

### Why one unit and not two

M4 admits two batches only when the minors split into two disjoint write sets by M6. They do not: `tools/loop/deploy_items.py` is read as a contract by nearly every item, `tools/gate-legs.json` is written by S36 and S37 with its generator, and `memory/HYGIENE.md` and the map move with both halves. The rule never requires the split, and the batch builds after every other unit, so a second unit buys no concurrency.

### Evidence

Each scope item restates its finding's corrected fix, and the report holds each finding's citation and the skeptic's probe. The lines this unit leans on, read at `04fefcde5c`:

- `tools/govkit/check_runbook_parity.py` pins `PROBLEM_PIN`, 17 at `04fefcde5c`; `tools/run-gates/selftest-budgets.txt` holds the `verdict-epoch self-test` row.
- `memory/guides/SESSION-KICKOFF.md` and `skills/session-kickoff/manifest-check.sh` name the `epoch` verb; `tools/push-main.sh`'s head comment and `#run_minter`'s two skips name the epoch legs.
- `tools/run-gates/regen.py#run_command` is the bounded runner, and `read_policy_key` has four copies, in `tools/push-main.sh`, `.githooks/pre-push`, `tools/run-gates/post-merge.sh` and `tools/unattended/unattended.sh`.
- `tools/push-main.sh#run_post_merge` writes the per-SHA log, and the `release.environments` row of `tools/policy/catalogue.toml` admits a dot in an environment name.
- `tools/unattended/unattended.sh --dispatch` refuses a glob in `--writes`, check 49.

### Migration

None. Every path is either new in this build or rewritten by a unit of it.

### Rollout

Live at this unit's pass, the last of the build. Spec text that a finding corrected stays as written on its unit, under M4; this spec is the correction, and its unit's ledger line for a superseded criterion points here.

### Files touched (estimate)

- `tools/loop/deploy_items.py`, `tools/loop/deploy_fixture.py`, `tools/loop/loop.toml`
- `tools/push-main.sh`, `tools/push-main.test.sh`, `tools/unattended/unattended.sh`, `.claude/hook-packs.json`
- `tools/runtime/waits.py`, `tools/runtime/points.toml`, `tools/runtime/kits_cut.py`, `tools/runtime/kit.toml`, `tools/playbook/kit-schema.toml`, `tools/playbook/kit_factory.py`, `tools/playbook/adopt_declarations.py`, `tools/playbook/render_playbook.py`
- `tools/lib/kit.toml`, `tools/govkit/registry.toml`, `tools/govkit/govkit.py`, `tools/govkit/selftest.py`, `tools/govkit/kit_release.py`, `tools/govkit/offer.py`, `tools/govkit/kit_walk.py`, `tools/govkit/adopter_reading.py`, `tools/govkit/matrix.py`
- `tools/govkit/check_runbook_parity.py`, `tools/govkit/subject-pins.tsv`, `tools/integrations/release.py`, `tools/integrations/release_fixture.py`, `tools/integrations/ci/ci_emit.py`, `tools/integrations/ci_import.py`
- `tools/integrations/kit.toml`, `tools/integrations/tracker_mirror.py`, `tools/integrations/engines/compose_systemd.py`, `tools/run-gates/kit_wiring.py`, `tools/run-gates/platform_matrix.py`, `tools/run-gates/remote_verdict.py`, `tools/run-gates/check_currency.py`, `tools/run-gates/selftest-budgets.txt`
- `tools/gate-legs.json`, rendered by `leg_factory.py --write`
- `tools/memory-tree/HYGIENE.template.md`, rendered to `memory/HYGIENE.md`
- `tools/memory-tree/record-kinds.toml`
- `memory/guides/SESSION-KICKOFF.md`, from its kit source, and `skills/session-kickoff/manifest-check.sh`
- `tools/unattended/PROTOCOL.template.md`, rendered to `memory/guides/UNATTENDED-PROTOCOL.md`
- `memory/map/features/row-grammar.md`, `memory/map/baseline.toml`
- `WIRE-INTO-PROJECT.md`, `help/roles.md`, `help/loop.md`, `help/managed-guards.md`
- `help/adopt.md`, `help/currency.md`, `help/deploy.md`, `help/install.md`, `help/kits.md`, `help/offers.md`, `help/platforms.md`, `help/release.md`, `help/upgrade-steps.md`
- `tools/unattended/VERBS.template.md`, rendered to `memory/guides/UNATTENDED-VERBS.md`
- `tools/loop/README.md`, `tools/integrations/README.md`, `tools/playbook/README.md`, `tools/run-gates/README.md`
- `tools/playbook/adopt-playbook.sh`, `tools/govkit/upgrade_steps.py`, `tools/govkit/steps/backlog_shards_to_builds.py`, `tools/govkit/steps/receipt_schema_5.py`
- `memory/map/features/runtime.md`, which claims the hook of S49, and the generated map, `memory/map/generated/`

## 5. Production-readiness checklist

- security — S44, S45, S54 and S62 are the write boundaries of a hostile clone and an operator's
  verb, each with a plant; S68 prices a machine-wide hook.
- perf / scale — S54's timeouts bound a tick; nothing else adds a read a landing feels.
- error / empty / loading states — each item names its refused state, and its criterion plants it.
- observability — each state prints the line its item names.
- risks — a batch this wide meets moved code at its pass, since every unit it lands on is built
  first; each item is re-read against source at the pass.
- testing — the criteria of §6 and the arms of §7.
- migration — none, §4.
- user docs — S28, S68 and S74 name theirs, and §4's Files touched lists each other page.

## 6. Acceptance criteria

- **AC1** — When `python tools/check-spec-tokens.py --list` runs at the close, it prints no `[leg]`
  hit on a dShippedRelease spec and names the six units under `ended-leg join`.
  Red when: a sibling's §7 reads as a dead leg with no successor.
- **AC2** — When `python inline_blocks.py --rows` runs it prints `remote_probe_py`, and `--check`
  with a drifted `check_currency.py` copy exits 1 naming it.
  Red when: a second literal table holds the block.
- **AC3** — When `python tools/govkit/govkit.py selfcheck` runs on the tree it exits 0, and with arm
  6c's exemption cut from a scratch copy it fails naming lib's row.
  Red when: the row reds selfcheck, or any path-less row passes.
- **AC4** — When `git grep -n -i "the fleet\b" -- WIRE-INTO-PROJECT.md` runs, its lines equal
  S7's kept list and S5's site, `never retro-reds the fleet`, is absent; planted back it turns red.
  Red when: the check demands a kept node-sense line go, or misses a renamed site.
- **AC5** — When `python kit_factory.py --conform` runs at the close it exits 0 over the descriptors
  holding `[[command]]` and `[[upgrade]]`, and a planted unknown key exits 1 naming it.
  Red when: a declared key reds, or the unknown-key arm stops reading.
- **AC6** — When `python kit_factory.py --conform` and `python check_layers.py` run at the close
  each exits 0, and a planted `resolve_kit_dir` edge with no row exits 1 naming the file.
  Red when: a new edge sits undeclared, or a core kit's probe reaches a non-core home.
- **AC7** — When `python deploy_fixture.py --case items-selftest` runs in a scratch copy whose
  `deploy_items.py#run_selftest` is stubbed to return 1, it exits 1 naming `--selftest`; stubbed to return 0, it exits 0.
  When `python -c` loads `tools/gate-legs.json` by `json.load`, the six legs S12 names as standing exist.
  Red when: a named arm runs in no leg, so a regression passes the bar.
- **AC8** — When `python deploy_fixture.py --case carries-walk` walks a landing, `read-landing`
  prints a `carries` value that is not `-`.
  Red when: `carries` stays `-` on a real landing.
- **AC9** — When `--deploy record` runs on a planted `held` outcome and on an `unlanded` one, each
  exits 1 naming the class and no ref exists.
  Red when: a non-landing is recorded and pinned by idempotence.
- **AC10** — When `tools/loop/loop.toml` is read at this unit's pass, the `offered` route of
  `item.kits.adopters` names `item.kits.offer`, whose row stands, and `python loop_lib.py --check` exits 0.
  Red when: a route names no item at the close.
- **AC11** — When `python kit_walk.py --fixture --plant hooks-install` runs, the ids `adopt.census` and
  `adopt.declarations` under `hook/` each have an order of their own and an open row of the receipt.
  Red when: one order overwrites the other.
- **AC12** — When `python kit_walk.py --fixture --plant backlog-step --stub terminal` runs over the shards
  case, `attend` prints the recipe and ends `attended` at exit 1, with no owner item and the step's row as it
  stood; after a hand migration a re-run sets `applied`.
  Red when: `attend` reports a failure every run on a shards tree.
- **AC13** — When `python core.py new tool-kit fixture-kit --layer layer.memory --purpose "x"` runs in a
  scratch copy it exits 0; with no `--purpose` it exits 2 naming it.
  Red when: a spelled command cannot exit 0.
- **AC14** — When `python waits.py sweep` runs on a planted dead holder past `leases.expiry-hours`,
  it raises one owner item, and a second sweep raises none.
  Red when: a dead holder's ticket stands with no signal.
- **AC15** — When `python deploy_fixture.py --case close-unreleased` answers the hold and walks, the
  row T3 transition holds the outcome as `release-outcome`, on a second node's `--deploy run` too.
  Red when: the transition carries nothing.
- **AC16** — When `python release_fixture.py --case environments` plants `["prod.eu"]` with its keys quoted, the tick
  reads them and refuses only by what they say; `check_policy.py` counts each engine value read.
  Red when: a read of a dotted name's key ends as no catalogue key.
- **AC17** — When `bash tools/push-main.sh --land` runs with `commits.squash` set and no loop kit,
  it prints `no loop kit` and lands.
  Red when: the lander calls a missing module.
- **AC18** — When `git grep -n -E 'govkit.py epoch|check-verdict-epoch|the epoch legs'` runs outside
  `memory/builds/`, it prints nothing, and `bash tools/check-dead-paths.sh --list` names no retired
  file.
  Red when: a reader of a retired name stays live.
- **AC19** — When `python tools/govkit/govkit.py version` runs on the tree it exits 0 with
  `KIT_GOVKIT_VERSION` read, and a planted constant in a landable-less entry of another kit exits 1.
  Red when: the exemption reads wider than `installable = false`.
- **AC20** — When `python deploy_fixture.py --case engine-current-stacked` runs with one records
  commit above the merge, `--deploy current` exits 0; with one above it that moves code, it exits 1 naming the file.
  Red when: a current merge routes to Test, or a tree nobody judged reads current.
- **AC21** — When `outcome <sha>` runs on `deploy_fixture.py --case review-range-second-node`, it
  prints T^1.
  Red when: a take-over node names a one-commit range.
- **AC22** — When `python adopter_reading.py --fixture --plant credential` has git call the helper, by `git credential fill`
  over a planted store whose path holds a space, git gets the secret of the row's host, and none for another host, for `http`
  or for a reference that resolves to nothing. No case makes an https read that needs a secret.
  Red when: a backslash path mangles under sh and reads as an access refusal.
- **AC23** — When `python tools/playbook/render_playbook.py --check-render --scope runbook` runs on
  a CRLF copy it exits 0, and `git diff --stat` over bytes outside the pair prints nothing.
  Red when: the render reds every CRLF checkout or flips the file.
- **AC24** — When `python -c` loads `tools/gate-legs.json` and reads the `deploy items` row, its
  argv ends `deploy_fixture.py`, `--all`; with the row cut from a scratch copy it reports none.
  Red when: the criterion cannot match a correct build.
- **AC25** — When `python deploy_fixture.py --case core-ceiling-later-landing` plants a later
  landing's start record, a killed bar still raises one `core-verdict` item.
  Red when: the first SHA loses its clock.
- **AC26** — When `git grep -n READ_POLICY_KEY_SH -- '*deploy_items.py'` runs, `run_deploy_core` asks the driver's copy
  of `read_policy_key` at the landed commit, and that function's text has one hash in `tools/push-main.sh`,
  `.githooks/pre-push`, `tools/run-gates/post-merge.sh` and `tools/unattended/unattended.sh`.
  Red when: a copy differs, so a legal spelling takes the wrong arm.
- **AC27** — When `python kit_wiring.py` runs with a stub `bash` first on PATH, it prints the same
  kit lines, each row's bound named.
  Red when: a row reaches the WSL launcher.
- **AC28** — When `python platform_matrix.py bar` runs with a stub `bash` first on PATH, the launch
  uses the resolved shell.
  Red when: the leg reds for a shell reason.
- **AC29** — When `git grep -c '"bash"' -- '*deploy_items.py'` runs at the close it prints nothing,
  and `inline_blocks.py --check` holds the block there.
  Red when: a bare argv reaches the WSL launcher.
- **AC30** — When `python ci_import.py --fixture --case leg` reads a job through `read_job_conclusion`, a matrix is green
  where each of its jobs is and a skipped job is passed over; `grep -n head_sha tools/integrations/ci_import.py` prints
  the test by which `read_job_runs` leaves out a run whose row lacks it.
  Red when: an imported leg reads green over a run of another commit.
- **AC31** — When `python platform_matrix.py verify --ci-rows <saved>` reads a `bar-linux` job
  through the real reader on a planted `gov-bar.yml` run in that directory of saved answers, it answers GREEN.
  Red when: the job reads `DEAD PROBE`, and `verify` exits 1 on every release.
- **AC32** — When `git grep -n '^def read_policy' -- tools/run-gates tools/integrations` runs, it prints
  `read_policy_value` of `verdict_backends.py` and `read_policy_at` of `verdict_flow.py`, and no line of the integrations
  kit, whose `ci_emit.py#read_supported_platforms` refuses with `does not read` where the loop kit is absent.
  Red when: one kit answers a missing policy kit two ways.
- **AC33** — When `python kit_factory.py --floor` runs it prints the bytes of `python-floor.txt`,
  and `ci_emit.py render` writes that value.
  Red when: a second floor reader ships.
- **AC34** — When `python cadence.py tick` meets the integrations kit's rows, `release` and `tracker-mirror`, in a
  scratch copy of the tree with no such kit, it prints `not installed` for each and takes no lease for it.
  Red when: a tick takes a lease and runs a missing file daily.
- **AC35** — When `python tools/govkit/check_runbook_parity.py` runs at the close it exits 0 with a
  value derived at the pass.
  Red when: the pin reds from the first unit to the last.
- **AC36** — When `python tools/codebase-map/test_codebase_map.py` runs on a planted scratch leg
  with no claim, it names it `UNCLAIMED`, and at the close it passes.
  Red when: a leg sits unclaimed or a stale claim stands.
- **AC37** — When `python tools/govkit/govkit.py selfcheck` runs at the close it exits 0, and a
  planted leg with no pin row fails.
  Red when: a new leg has no subject on record.
- **AC38** — When `grep -c 'tools/\*/kit.toml' <this unit's ledger>` runs it prints 0, and the
  ledger lists each path.
  Red when: a glob reaches `--dispatch --writes`.
- **AC39** — When `python -c` reads `.claude/hook-packs.json`, its `SessionStart` packs name
  `session-tick.sh`, in the row `session-tick`.
  Red when: gov's cadence reads `not ready` and no tag is cut.
- **AC40** — When `python record_kinds.py --check` runs at the close it exits 0, and the
  `gen:record-kinds` region of `memory/HYGIENE.md` holds each new kind.
  Red when: a kind's row sits outside the rendered region.
- **AC41** — When `python deploy_fixture.py --case engine-records-unqueued` runs `admit --slug` for a build with no
  entry, the queue gains one and the ask waits its turn.
  Red when: an unqueued landing passes the queue.
- **AC42** — When a planted lander lands and `land` runs again in
  `python deploy_items.py --fixture --plant class-held-already`, the record stands whole with `again: nothing-pushed`
  below it, and `outcome <sha>` still prints `landed-gated` and the first prior tip.
  Red when: a retry destroys the gated evidence.
- **AC43** — When `python deploy_fixture.py --case review-rewalk` runs the walk again over a landing whose review was
  fired, one `--trigger` is fired in all.
  Red when: a re-walk re-fires the review.
- **AC44** — When `python offer.py --fixture --plant link-out` runs, nothing is written past the clone
  and the disposition reads `undeliverable`.
  Red when: the order's write leaves the clone.
- **AC45** — When `python offer.py --fixture --plant grant-wide` plants a remote that never answered the probe
  and a probe ref that will not go, neither reads as a scoped grant, and the second is raised naming the ref.
  Red when: a dead remote reads as a scoped grant.
- **AC46** — When `python offer.py --fixture --plant pushed` offers a release a second time, it
  prints `already offered` and the remote stands as it was, and `--plant table` reads an update's exit 2 as `undeliverable`.
  Red when: a retry reads non-fast-forward, or an exit has no row.
- **AC47** — When `python offer.py --fixture --plant census` runs on the shipped engine, it exits 0;
  `--plant census-unguarded`, a guard whose answer decides nothing, exits 1 naming the function.
  Red when: a dead read passes the arm, or a correct build reds.
- **AC48** — When `python receipt_schema_5.py --fixture --case tagged-clone` runs, its second clone, made with `--no-tags`
  of a remote that holds a release tag, holds none: `apply` from it exits 2 naming the fetch and writes nothing.
  Red when: a CI checkout defeats `install.from`.
- **AC49** — When `python release_fixture.py --case out-of-band-move` plants an operator's move under a promotion and
  under a rollback, each pass ends with its lease handed back and another session picks at once, with no
  `skip · held elsewhere`; a planted exit 255 reads unreachable.
  Red when: E's lease sits held by a pass that ended.
- **AC50** — When `python offer.py --fixture --plant lost-orphaned` offers over a planted lost
  change, the change record of the ended row in gov's checkout alone, the order names it once.
  Red when: a lost change is reported nowhere.
- **AC51** — When `python platform_matrix.py bar --case records` runs `verify` on a stub `uname` under
  `platforms.verify = bar`, this host's platform reads off the verdict its own bar left for the tree, green at exit 0 and
  red at exit 1; `--case bar` holds that the leg exits 0 for that platform.
  Red when: the value can never pass on its default set.
- **AC52** — When `python tools/govkit/govkit.py register` runs with `--key a..b`, a `-x` branch, a
  `-x` remote and a newline name, each exits 2, naming the value, or the flag for the remote; a changed remote exits 2
  naming `--move-remote`, and with that flag it is taken.
  Red when: a value breaks a ref, an argv or the row.
- **AC53** — When `python kit_release.py --fixture --case span-dead` and
  `--case tag-refused` run, the first leaves a refused record out with a line and the second leaves no local tag.
  Red when: one forged record stops every release, or an unpushed tag reads as a witness.
- **AC54** — When `python check_currency.py --fixture --plant leg` and `--plant hung-remote`
  run, the first reds a record past its days naming the age and the second reads `unverified` inside its timeout.
  Red when: an old `within` stays green, or a hung remote holds the tick.
- **AC55** — When `python deploy_fixture.py --case engine-current-verdicts` plants `DEAD PROBE`,
  `HELD` and `NONE`, each exits 2 and writes no `comparison` record, and the line for `NONE` says to run the bar.
  Red when: a network fault costs a re-test.
- **AC56** — When `python deploy_items.py --fixture --plant two-nodes-one-turn` runs, the first
  process sits on the sentinel inside the stub push before the second starts, and the overlap reads
  from the writes.
  Red when: the criterion passes with no race.
- **AC57** — When `python ci_import.py --fixture --case leg` runs, a job that concluded `failure` or `cancelled` and a matrix
  with one `timed_out` row read `RED`, and a run that has not ended reads `NONE`; a job that was `skipped` gives no answer of
  its own, and the commit before it answers. With `--case test-table`, `cd app && pytest` passes the test-job read. No case
  plants `neutral`, or one skipped row in a matrix: by that program's `read_job_conclusion` the first is `RED`,
  and the second is left out, so the other rows decide.
  Red when: a failing matrix reads green.
- **AC58** — When `grep -n CLAUDE_PROJECT_DIR managed-guards.md` runs it prints the operator's rule,
  and §5 of this unit states the probe's reading.
  Red when: a machine policy runs a repository's own file unpriced.
- **AC59** — When `python kit_factory.py --conform` runs at the close it prints the entry count, and
  units 9's and 21's ledger lines cite that printed count.
  Red when: a typed total stands beside the derived one.
- **AC60** — When `python release_fixture.py --case out-of-band-move` and `--case stale-rollback` run, they print
  `stale · compare-and-swap refused` for promote and rollback alike.
  Red when: two spellings of one line.
- **AC61** — When `grep -n -e --record-as tools/govkit/steps/backlog_shards_to_builds.py` runs, it prints the recipe's
  first command, and `python kit_walk.py --fixture --plant backlog-step` holds that the order carries both commands.
  Red when: the owner's first command fails.
- **AC62** — When `bash tools/check-template-size.sh memory/guides/UNATTENDED-PROTOCOL.md` runs
  after the render it exits 0.
  Red when: the guide crosses its limit by one byte.
- **AC63** — When `python adopt_declarations.py --fixture --plant value-changed --stub terminal` changes a ruled
  value it proposes the key once, and none while the value stands and another line of the file moves.
  Red when: a changed house default stays silent for ever.

## 7. Gates

`codebase-map coverage + freshness` · `govkit selfcheck` · `kit/dogfood doc parity` · `govkit runbook parity` · `every held leg is budgeted, every budget row resolves` · `dead-path carriers (deleted files still named)` · `unattended protocol size` · `unattended kit gate` · `check-wiring self-test` · `push-main self-test` · `policy fixtures` · `policy check` · `govkit selftest` · `manifest-check self-test` · `scratch-guard self-test` · `recall floor` · `recall floor arms` · `run-gates canary` · `run-gates gov canary` · `measure-legs selftest` · `lexicon naming predicates` · `govkit refusal join` · `govkit acceptance matrix` · `playbook render selftest` · `spec tokens (a spec's own names resolve)` · `memory hygiene` · `driver populations (verbs rowed, free-text verbs driven, conf keys defaulted)` · `tier2-review self-test` · `runtime session-binding fixtures` · `runtime workspace fixtures` · `commit-keys selftest` · `record door fixtures` · `adopt instructions selftest` · `integrations adapters` · `integrations release` · `compose-systemd engine fixtures` · `offer selftest` · `kit walk selftest` · `emitted ci self-test` · `run-gates adopter e2e` · `tracker mirror selftest`

New arm: tools/loop/deploy_fixture.py · covers AC7 AC8 AC9 AC15 AC20 AC21 AC25 AC41 AC42 AC43 AC55 · one planted case per criterion, its failing case each item's change cut out in turn · none

New arm: tools/push-main.test.sh · covers AC17 AC56 · a stubbed loop kit, its failing case a call of a loop kit that is absent · none

New arm: tools/govkit/offer.py · covers AC44 AC45 AC46 AC47 AC50 · one plant per criterion, its failing case `link-out` writing outside the clone · none

New arm: tools/integrations/release_fixture.py · covers AC16 AC49 AC60 · the planted cases, their failing case a dotted name's key read unquoted · none

## 8. Open questions

- **F1 — One batch or two (§4)?** Options: (a) one unit; (b) two, by M6. (b) has no disjoint split,
  since both halves read `tools/loop/deploy_items.py` as a contract. RESOLVED (agent, 2026-10-30,
  delegated): (a), rung 3. widens: none · relaxes: none
- **F2 — What keeps govkit's version check, S29?** Options: (a) govkit declares `none` and leaves
  the population; (b) unit 10's rule exempts `installable = false` by name. (a) drops
  DEPL-dGaugedVintage-1's check unannounced. RESOLVED (agent, 2026-10-30, delegated): (b), rung 3.
  widens: none · relaxes: none

## 9. Revision log

- rev-1 · 2026-10-30 · initial draft, promoted from review the 77 minors, one scope item per raw id of the round-1 spec audit.
- rev-2 · 2026-11-01 · §3 · the Edges gain the mirror of each edge the round-2 spec audit's promoted units declare toward this unit (units 106); no scope, design or criterion moved.
- rev-3 · 2026-11-01 · §3 · the Edges gain the mirror of each edge the round-5 spec audit's promoted units declare toward this unit (units 144); no scope, design or criterion moved.
- rev-4 · 2026-11-03 · §2 S59 · the exit-3 re-read names its surface, TOOL-dPlacedRequest-34 S22's `--lease status run release <E>` and its sixth TAB field, the field DEPL-dShippedRelease-138 S48 reads for the build lease; S48 is not widened and the exit-3 behaviour does not change.
- rev-4 · 2026-11-04 · S20, AC13 · the factory `core.py new kit` becomes `core.py new tool-kit` in those items. Every plain-prose kit stays. Cause: PLAY-dOrderedCharter-65 renamed the kind, and this is an outside write recorded by dOrderedCharter under `2026-11-04-prompt-PLAY-dOrderedCharter-65-kind-rename-fold-brief`; no other meaning moved.
- rev-5 · 2026-11-12 · S20 S59 AC13 · two rev-4 entries were written in parallel, main's on S59 and dOrderedCharter's on S20 and AC13, and neither moved the other's items; this rev holds both. An outside write recorded by dOrderedCharter under `2026-11-11-prompt-PLAY-dOrderedCharter-83-spec-brief`.
- rev-6 · 2026-12-03 · §7 · the leg line gains `driver populations (verbs rowed, free-text verbs driven, conf keys defaulted)` and `tier2-review self-test`, guarding `tools/unattended/unattended.sh`, as the spec-token checker named it at 7c685cecc, by the brief 2026-12-03-prompt-DEPL-dShippedRelease-1-spec-tokens-brief; nothing else moved.
- rev-7 · 2026-12-26 · §2 S5 to S8, S12, S18, S19, S21, S23, S26 to S29, S35, S36, S41, S42, S49, S68, S72, S76 and S77, §4, §6 AC4, AC14, AC15, AC26, AC31 and AC39, §7, §10 · re-grounded on HEAD `04fefcde5c` and on the siblings re-grounded with it: units 6, 10, 21 and 31 now state S6, S8, S26 and S72 whole and S23, S27, S28 and S29 in part, the attended step is read off the receipt's `steps`, the turn is the landing ticket, row T10 is T3, the session tick is a hook pack, the lander's key verb takes no slug, the remote reader takes its job from the `backend` row and run-gates holds its policy adapter, citations become symbols, the leg line gains what the write set trips, and the retired reuse lookup gives way to the scouts' records, by the brief 2026-12-26-prompt-DEPL-dShippedRelease-1-reground-brief. Correction pass, the same day, §2 S74, §4, §6 AC41: the `deploy items` row sits in `tools/govkit/registry.toml` (DEPL-dShippedRelease-1 F5), which Files touched already lists, so `tools/loop/kit.toml` leaves it, the outcome directory holds one file per SHA, and the fixture build `fy`, which the slug grammar refuses, is `fixtureTwo`.
- rev-8 · 2026-12-27 · §7 · the leg line gains `integrations adapters` and `integrations release`, whose guards Files touched trips since DEPL-dShippedRelease-15's kit, as the spec-token checker named it at 25a6a4b691, by the brief 2026-12-27-prompt-DEPL-dShippedRelease-94-spec-legs-brief; nothing else moved.
- rev-9 · 2026-12-28 · §7 · the leg line gains compose-systemd engine fixtures, whose guard Files touched trips since DEPL-dShippedRelease-6's engine, as the spec-token checker named it at 738ecd3097, by the brief 2026-12-28-prompt-DEPL-dShippedRelease-77-spec-legs-brief; nothing else moved.
- rev-10 · 2026-12-29 · §7 · the leg line gains offer selftest, whose guard Files touched trips since DEPL-dShippedRelease-16's offer, as the spec-token checker named it at 0ad3e9c53d, by the brief 2026-12-29-prompt-DEPL-dShippedRelease-119-spec-legs-brief; nothing else moved.
- rev-11 · 2026-12-29 · §7 · the leg line gains kit walk selftest, whose guard Files touched trips since DEPL-dShippedRelease-29's report, as the spec-token checker named it at 8b9ddfbb7b, by the brief 2026-12-29-prompt-DEPL-dShippedRelease-18-spec-legs-brief; nothing else moved.
- rev-12 · 2026-12-29 · §7 · the leg line gains emitted ci self-test, whose guard Files touched trips since DEPL-dShippedRelease-8's kit folder, as the spec-token checker named it at 06a098f866, by the brief 2026-12-29-prompt-DEPL-dShippedRelease-54-spec-legs-brief; nothing else moved.
- rev-13 · 2026-12-29 · §7 · the leg line gains run-gates adopter e2e, whose guard Files touched trips since DEPL-dShippedRelease-54 widened it, as the spec-token checker named it at 172e7bb6d8, by the brief 2026-12-29-prompt-DEPL-dShippedRelease-57-spec-legs-brief; nothing else moved.
- rev-14 · 2026-12-30 · §7 · the leg line gains tracker mirror selftest, whose guard Files touched trips since DEPL-dShippedRelease-22's mirror, as the spec-token checker named it at 92e9128e9d, by the brief 2026-12-30-prompt-DEPL-dShippedRelease-126-spec-legs-brief; nothing else moved.
- rev-15 · 2026-12-30 · §2 S12, §4 Why one unit and not two, §6 AC7, §7's first arm line · the legs `offer selftest`, `kit walk selftest` and `tracker mirror selftest` stand, since 7614cecde6, 298cfa0fa8 and e3585c4f3e, and so do the fixtures of units 7, 19 and 26 on their own legs, so what is left of S12 is the plants of `tools/loop/deploy_items.py`, which no leg of `tools/gate-legs.json` runs at e5c9f664b3; AC7 asked that leg's argv for a word AC24 leaves no room for, and now reads a case; by the brief 2026-12-30-prompt-DEPL-dShippedRelease-128-spec-legs-brief. No status, label or number moved.
- rev-16 · 2026-12-30 · §2 S12, S17, S19, S24, S30, S36, S40, S42, S44, S49, S52, S54, S56, S57, S59 to S63, S65, S70 and S77, §3's edge to unit 28, §4 Files touched, §5's user docs line, §6 AC10 to AC12, AC16, AC20, AC26, AC30, AC32, AC34, AC39, AC41 to AC47, AC49 to AC55, AC60, AC61 and AC63, §7's arm lines for the lander, the offer and the release fixture · the built unit's deviation records folded, each checked against the pass commit `f395ed15b6`: 2026-11-03-build-DEPL-dShippedRelease-78-deviation-781 (S59's lease-epoch surface, which rev-4 wrote and which stands), 2026-12-30-build-DEPL-dShippedRelease-78-deviation-1287 (the driver's copy answers `GATE_POST_MERGE`, and the lander gains no verb), 2026-12-30-build-DEPL-dShippedRelease-78-deviation-1288 (a dotted name is read under a quoted key), 2026-12-30-build-DEPL-dShippedRelease-78-deviation-1289 (the reader of an imported job stays its own), 2026-12-30-build-DEPL-dShippedRelease-78-deviation-1290 (the integrations kit calls the loop kit's reader, and run-gates keeps two), 2026-12-30-build-DEPL-dShippedRelease-78-deviation-1291 (this host's record under `bar` is the verdict its runner writes), 2026-12-30-build-DEPL-dShippedRelease-78-deviation-1292 (a merge under a commit that moves more than records is stale, and an unread verdict exits 2), 2026-12-30-build-DEPL-dShippedRelease-78-deviation-1293 (the program's own self-test runs its plants side by side; AC7 stands as it read), 2026-12-30-build-DEPL-dShippedRelease-78-deviation-1294 (a landing's record gains the line `again`), 2026-12-30-build-DEPL-dShippedRelease-78-deviation-1295 (the census grades each spawn in its own function), 2026-12-30-build-DEPL-dShippedRelease-78-deviation-1296 (the hook ids, the link and the trailer are as units 16 and 17 chose), 2026-12-30-build-DEPL-dShippedRelease-78-deviation-1297 (a refused record is left out of the notes with a line), 2026-12-30-build-DEPL-dShippedRelease-78-deviation-1298 (the cadence itself says that a kit is absent), 2026-12-30-build-DEPL-dShippedRelease-78-deviation-1299 (a recipe says so by its exit), 2026-12-30-build-DEPL-dShippedRelease-78-deviation-1300 (a child process of gov's renderer makes the offered report), 2026-12-30-build-DEPL-dShippedRelease-78-deviation-1301 (a pass whose swap was refused hands its lease back), 2026-12-30-build-DEPL-dShippedRelease-78-deviation-1302 (the hash stands on the ruling's Subject), 2026-12-30-build-DEPL-dShippedRelease-78-deviation-1303 (gov's own table holds the session tick), 2026-12-30-build-DEPL-dShippedRelease-78-deviation-1304 (a remote is named by its flag, and moves under one), 2026-12-30-build-DEPL-dShippedRelease-78-deviation-1305 (each criterion it names is spelled on the case that holds it, by the acceptance ledger) and 2026-12-30-build-DEPL-dShippedRelease-78-deviation-1306 (the files beyond the list); by the brief 2026-12-30-prompt-DEPL-dShippedRelease-78-fold. No status and no criterion's label or number moved.
- rev-17 · 2026-12-30 · §2 S67, §4 Files touched, §6 AC22, AC48 and AC57 · each says what the code at 506d4a27c0 does: the cases AC22, AC48 and AC57 named are in no program, so AC22 names the plant `credential`, AC48 the case `tagged-clone`, and AC57 the cases `leg` and `test-table`, with what no case plants said in words; S67 states the skipped row as unit 19 built it, left out before the rest are judged, where it asked `success` of every row; Files touched gains `tools/govkit/matrix.py`, which the pass commit `f395ed15b6` changed; by the brief 2026-12-30-prompt-DEPL-dShippedRelease-141-spec-legs-brief. No status, label or number moved.
- rev-18 · 2026-12-30 · no section but this one · the deviation records of the fix pass over the closing review's round 1, each checked against its commit `639ccbd691`, where the code does what each says. Every one departs from another unit's spec and is left to that spec, and nothing here states what it replaced: 2026-12-30-build-DEPL-dShippedRelease-78-deviation-1384 from S8 of DEPL-dShippedRelease-25 (the down of the receipt step waits by gov's declared order), 2026-12-30-build-DEPL-dShippedRelease-78-deviation-1385 from S6 of DEPL-dShippedRelease-16 (an update that left the receipt where it was is offered as an order), 2026-12-30-build-DEPL-dShippedRelease-78-deviation-1386 from S2 of DEPL-dShippedRelease-17 (an answer nobody reads is refused, and one that a seeded conf holds is written there), 2026-12-30-build-DEPL-dShippedRelease-78-deviation-1387 from S8 of DEPL-dShippedRelease-27 (a hook that was not wired is a finding, but for a target that took no settings-merge kit) and 2026-12-30-build-DEPL-dShippedRelease-78-deviation-1388 from S9 of DEPL-dShippedRelease-27 (the trust order is written ahead of the first upgrade step and settled at the end); by the brief 2026-12-30-prompt-DEPL-dShippedRelease-78-fold-2. No scope item, no status and no criterion's text, label or number moved.

## 10. Reuse audit

The seams extended are named per item by the report's corrected fixes, each a seam of the unit it
lands on.
The scouts' five records, `reuse-scout-a` to `-e` of this build, name no second home for any item,
nor did the since-retired `reuse_lookup` probes of units 49 to 77, so no item mints a seam of its own, and S42 and S43 remove a duplicate rather than add one. The
recall probe surfaced the report's items, which this spec follows.

Recall terms used:
`python tools/memory-recall/query.py "how does the deploy walk resume after a held item and which items hold the lease" --terms "deploy walk idempotent held exit run_deploy_items landing record tombstone lease unlease close"`
