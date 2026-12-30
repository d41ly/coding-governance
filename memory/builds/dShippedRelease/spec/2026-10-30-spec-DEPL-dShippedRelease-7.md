# DEPL-dShippedRelease-7 — the adopter register read and the currency watch: `kits.currency` in each adopter, `kits.adopters` in gov

**Status:** CLOSED · rev-6 · 2026-12-29 · node d · Tier-2 · base 04fefcde · streams deployer · order 19 · advances DEPL-dShippedRelease-32

**Carries:** cl-dClosedLoop-0417@3e86117a whole
**Carries:** node:item.kits.currency
**Carries:** node:item.kits.adopters
**Carries:** node:record-kind.currency
**Carries:** node:policy-key.deploy.currency
**Carries:** node:policy-key.currency.max-behind
**Carries:** node:policy-key.currency.on-behind
**Carries:** node:policy-key.kits.host
**Carries:** node:policy-key.kits.watch-cadence

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-10-30-build-DEPL-dShippedRelease-1-agent-ledger.md](../build/2026-10-30-build-DEPL-dShippedRelease-1-agent-ledger.md) | log | DEPL-dShippedRelease-1 DEPL-dShippedRelease-2 DEPL-dShippedRelease-3 DEPL-dShippedRelease-4 DEPL-dShippedRelease-5 DEPL-dShippedRelease-6 DEPL-dShippedRelease-8 DEPL-dShippedRelease-9 DEPL-dShippedRelease-10 DEPL-dShippedRelease-11 DEPL-dShippedRelease-12 DEPL-dShippedRelease-13 DEPL-dShippedRelease-14 DEPL-dShippedRelease-15 DEPL-dShippedRelease-16 DEPL-dShippedRelease-17 DEPL-dShippedRelease-18 DEPL-dShippedRelease-19 DEPL-dShippedRelease-20 DEPL-dShippedRelease-21 DEPL-dShippedRelease-22 DEPL-dShippedRelease-23 DEPL-dShippedRelease-24 DEPL-dShippedRelease-25 DEPL-dShippedRelease-26 DEPL-dShippedRelease-27 DEPL-dShippedRelease-28 DEPL-dShippedRelease-29 DEPL-dShippedRelease-30 DEPL-dShippedRelease-31 DEPL-dShippedRelease-49 DEPL-dShippedRelease-50 DEPL-dShippedRelease-51 DEPL-dShippedRelease-52 DEPL-dShippedRelease-53 DEPL-dShippedRelease-54 DEPL-dShippedRelease-55 DEPL-dShippedRelease-56 DEPL-dShippedRelease-57 DEPL-dShippedRelease-58 DEPL-dShippedRelease-59 DEPL-dShippedRelease-60 DEPL-dShippedRelease-61 DEPL-dShippedRelease-62 DEPL-dShippedRelease-63 DEPL-dShippedRelease-64 DEPL-dShippedRelease-65 DEPL-dShippedRelease-66 DEPL-dShippedRelease-67 DEPL-dShippedRelease-68 DEPL-dShippedRelease-69 DEPL-dShippedRelease-70 DEPL-dShippedRelease-71 DEPL-dShippedRelease-72 DEPL-dShippedRelease-73 DEPL-dShippedRelease-74 DEPL-dShippedRelease-75 DEPL-dShippedRelease-76 DEPL-dShippedRelease-77 DEPL-dShippedRelease-78 DEPL-dShippedRelease-79 DEPL-dShippedRelease-80 DEPL-dShippedRelease-81 DEPL-dShippedRelease-82 DEPL-dShippedRelease-83 DEPL-dShippedRelease-84 DEPL-dShippedRelease-85 DEPL-dShippedRelease-86 DEPL-dShippedRelease-87 DEPL-dShippedRelease-88 DEPL-dShippedRelease-89 DEPL-dShippedRelease-90 DEPL-dShippedRelease-91 DEPL-dShippedRelease-92 DEPL-dShippedRelease-93 DEPL-dShippedRelease-94 DEPL-dShippedRelease-95 DEPL-dShippedRelease-96 DEPL-dShippedRelease-97 DEPL-dShippedRelease-98 DEPL-dShippedRelease-99 DEPL-dShippedRelease-100 DEPL-dShippedRelease-101 DEPL-dShippedRelease-102 DEPL-dShippedRelease-103 DEPL-dShippedRelease-104 DEPL-dShippedRelease-105 DEPL-dShippedRelease-106 DEPL-dShippedRelease-108 DEPL-dShippedRelease-109 DEPL-dShippedRelease-110 DEPL-dShippedRelease-111 DEPL-dShippedRelease-112 DEPL-dShippedRelease-113 DEPL-dShippedRelease-114 DEPL-dShippedRelease-115 DEPL-dShippedRelease-116 DEPL-dShippedRelease-117 DEPL-dShippedRelease-118 DEPL-dShippedRelease-119 DEPL-dShippedRelease-120 DEPL-dShippedRelease-121 DEPL-dShippedRelease-122 DEPL-dShippedRelease-123 DEPL-dShippedRelease-124 DEPL-dShippedRelease-125 DEPL-dShippedRelease-126 DEPL-dShippedRelease-127 DEPL-dShippedRelease-128 DEPL-dShippedRelease-129 DEPL-dShippedRelease-130 DEPL-dShippedRelease-131 DEPL-dShippedRelease-132 DEPL-dShippedRelease-133 DEPL-dShippedRelease-134 DEPL-dShippedRelease-135 DEPL-dShippedRelease-136 DEPL-dShippedRelease-137 DEPL-dShippedRelease-138 DEPL-dShippedRelease-140 DEPL-dShippedRelease-141 DEPL-dShippedRelease-142 DEPL-dShippedRelease-143 DEPL-dShippedRelease-144 DEPL-dShippedRelease-145 DEPL-dShippedRelease-178 DEPL-dShippedRelease-179 |
| [2026-10-30-build-DEPL-dShippedRelease-1-spec-stage-returns.md](../build/2026-10-30-build-DEPL-dShippedRelease-1-spec-stage-returns.md) | research | DEPL-dShippedRelease-1 DEPL-dShippedRelease-2 DEPL-dShippedRelease-3 DEPL-dShippedRelease-4 DEPL-dShippedRelease-5 DEPL-dShippedRelease-6 DEPL-dShippedRelease-8 DEPL-dShippedRelease-9 DEPL-dShippedRelease-10 DEPL-dShippedRelease-11 DEPL-dShippedRelease-12 DEPL-dShippedRelease-13 DEPL-dShippedRelease-14 DEPL-dShippedRelease-15 DEPL-dShippedRelease-16 DEPL-dShippedRelease-17 DEPL-dShippedRelease-18 DEPL-dShippedRelease-19 DEPL-dShippedRelease-20 DEPL-dShippedRelease-21 DEPL-dShippedRelease-22 DEPL-dShippedRelease-23 DEPL-dShippedRelease-24 DEPL-dShippedRelease-25 DEPL-dShippedRelease-26 DEPL-dShippedRelease-27 DEPL-dShippedRelease-28 DEPL-dShippedRelease-29 DEPL-dShippedRelease-30 DEPL-dShippedRelease-31 |
| [2026-10-30-build-DEPL-dShippedRelease-7-reuse-scout-d.md](../build/2026-10-30-build-DEPL-dShippedRelease-7-reuse-scout-d.md) | research | DEPL-dShippedRelease-16 DEPL-dShippedRelease-17 DEPL-dShippedRelease-18 DEPL-dShippedRelease-20 DEPL-dShippedRelease-25 DEPL-dShippedRelease-28 DEPL-dShippedRelease-29 DEPL-dShippedRelease-31 |
| [2026-12-26-build-DEPL-dShippedRelease-1-role-metrics.tsv](../build/2026-12-26-build-DEPL-dShippedRelease-1-role-metrics.tsv) | log | DEPL-dShippedRelease-1 DEPL-dShippedRelease-2 DEPL-dShippedRelease-3 DEPL-dShippedRelease-4 DEPL-dShippedRelease-5 DEPL-dShippedRelease-6 DEPL-dShippedRelease-8 DEPL-dShippedRelease-9 DEPL-dShippedRelease-10 DEPL-dShippedRelease-11 DEPL-dShippedRelease-12 DEPL-dShippedRelease-13 DEPL-dShippedRelease-14 DEPL-dShippedRelease-15 DEPL-dShippedRelease-16 DEPL-dShippedRelease-17 DEPL-dShippedRelease-18 DEPL-dShippedRelease-19 DEPL-dShippedRelease-20 DEPL-dShippedRelease-21 DEPL-dShippedRelease-22 DEPL-dShippedRelease-23 DEPL-dShippedRelease-24 DEPL-dShippedRelease-25 DEPL-dShippedRelease-26 DEPL-dShippedRelease-27 DEPL-dShippedRelease-28 DEPL-dShippedRelease-29 DEPL-dShippedRelease-30 DEPL-dShippedRelease-31 DEPL-dShippedRelease-49 DEPL-dShippedRelease-50 DEPL-dShippedRelease-51 DEPL-dShippedRelease-52 DEPL-dShippedRelease-53 DEPL-dShippedRelease-54 DEPL-dShippedRelease-55 DEPL-dShippedRelease-56 DEPL-dShippedRelease-57 DEPL-dShippedRelease-58 DEPL-dShippedRelease-59 DEPL-dShippedRelease-60 DEPL-dShippedRelease-61 DEPL-dShippedRelease-62 DEPL-dShippedRelease-63 DEPL-dShippedRelease-64 DEPL-dShippedRelease-65 DEPL-dShippedRelease-66 DEPL-dShippedRelease-67 DEPL-dShippedRelease-68 DEPL-dShippedRelease-69 DEPL-dShippedRelease-70 DEPL-dShippedRelease-71 DEPL-dShippedRelease-72 DEPL-dShippedRelease-73 DEPL-dShippedRelease-74 DEPL-dShippedRelease-75 DEPL-dShippedRelease-76 DEPL-dShippedRelease-77 DEPL-dShippedRelease-78 DEPL-dShippedRelease-79 DEPL-dShippedRelease-80 DEPL-dShippedRelease-81 DEPL-dShippedRelease-82 DEPL-dShippedRelease-83 DEPL-dShippedRelease-84 DEPL-dShippedRelease-85 DEPL-dShippedRelease-86 DEPL-dShippedRelease-87 DEPL-dShippedRelease-88 DEPL-dShippedRelease-89 DEPL-dShippedRelease-90 DEPL-dShippedRelease-91 DEPL-dShippedRelease-92 DEPL-dShippedRelease-93 DEPL-dShippedRelease-94 DEPL-dShippedRelease-95 DEPL-dShippedRelease-96 DEPL-dShippedRelease-97 DEPL-dShippedRelease-98 DEPL-dShippedRelease-99 DEPL-dShippedRelease-100 DEPL-dShippedRelease-101 DEPL-dShippedRelease-102 DEPL-dShippedRelease-103 DEPL-dShippedRelease-104 DEPL-dShippedRelease-105 DEPL-dShippedRelease-106 DEPL-dShippedRelease-108 DEPL-dShippedRelease-109 DEPL-dShippedRelease-110 DEPL-dShippedRelease-111 DEPL-dShippedRelease-112 DEPL-dShippedRelease-113 DEPL-dShippedRelease-114 DEPL-dShippedRelease-115 DEPL-dShippedRelease-116 DEPL-dShippedRelease-117 DEPL-dShippedRelease-118 DEPL-dShippedRelease-119 DEPL-dShippedRelease-120 DEPL-dShippedRelease-121 DEPL-dShippedRelease-122 DEPL-dShippedRelease-123 DEPL-dShippedRelease-124 DEPL-dShippedRelease-125 DEPL-dShippedRelease-126 DEPL-dShippedRelease-127 DEPL-dShippedRelease-128 DEPL-dShippedRelease-129 DEPL-dShippedRelease-130 DEPL-dShippedRelease-131 DEPL-dShippedRelease-132 DEPL-dShippedRelease-133 DEPL-dShippedRelease-134 DEPL-dShippedRelease-135 DEPL-dShippedRelease-136 DEPL-dShippedRelease-137 DEPL-dShippedRelease-138 DEPL-dShippedRelease-140 DEPL-dShippedRelease-141 DEPL-dShippedRelease-142 DEPL-dShippedRelease-143 DEPL-dShippedRelease-144 DEPL-dShippedRelease-145 DEPL-dShippedRelease-178 DEPL-dShippedRelease-179 |
| [2026-12-29-build-DEPL-dShippedRelease-7-1-acceptance-ledger.md](../build/2026-12-29-build-DEPL-dShippedRelease-7-1-acceptance-ledger.md) | log | — |
| [2026-12-29-build-DEPL-dShippedRelease-7-deviation-1112.md](../build/2026-12-29-build-DEPL-dShippedRelease-7-deviation-1112.md) | deviation | — |
| [2026-12-29-build-DEPL-dShippedRelease-7-deviation-1113.md](../build/2026-12-29-build-DEPL-dShippedRelease-7-deviation-1113.md) | deviation | — |
| [2026-12-29-build-DEPL-dShippedRelease-7-deviation-1114.md](../build/2026-12-29-build-DEPL-dShippedRelease-7-deviation-1114.md) | deviation | — |
| [2026-12-29-build-DEPL-dShippedRelease-7-deviation-1115.md](../build/2026-12-29-build-DEPL-dShippedRelease-7-deviation-1115.md) | deviation | — |
| [2026-12-29-build-DEPL-dShippedRelease-7-deviation-1116.md](../build/2026-12-29-build-DEPL-dShippedRelease-7-deviation-1116.md) | deviation | — |
| [2026-12-29-build-DEPL-dShippedRelease-7-deviation-1117.md](../build/2026-12-29-build-DEPL-dShippedRelease-7-deviation-1117.md) | deviation | — |
| [2026-12-29-build-DEPL-dShippedRelease-7-deviation-1118.md](../build/2026-12-29-build-DEPL-dShippedRelease-7-deviation-1118.md) | deviation | — |
| [2026-12-29-build-DEPL-dShippedRelease-7-deviation-1119.md](../build/2026-12-29-build-DEPL-dShippedRelease-7-deviation-1119.md) | deviation | — |
| [2026-12-29-build-DEPL-dShippedRelease-7-deviation-1120.md](../build/2026-12-29-build-DEPL-dShippedRelease-7-deviation-1120.md) | deviation | — |
| [2026-12-29-build-DEPL-dShippedRelease-7-deviation-1121.md](../build/2026-12-29-build-DEPL-dShippedRelease-7-deviation-1121.md) | deviation | — |
| [2026-12-29-build-DEPL-dShippedRelease-7-deviation-1122.md](../build/2026-12-29-build-DEPL-dShippedRelease-7-deviation-1122.md) | deviation | — |
| [2026-12-29-build-DEPL-dShippedRelease-7-deviation-1123.md](../build/2026-12-29-build-DEPL-dShippedRelease-7-deviation-1123.md) | deviation | — |
| [2026-12-30-build-DEPL-dShippedRelease-1-seen-red.md](../build/2026-12-30-build-DEPL-dShippedRelease-1-seen-red.md) | journal | DEPL-dShippedRelease-1 DEPL-dShippedRelease-3 DEPL-dShippedRelease-4 DEPL-dShippedRelease-6 DEPL-dShippedRelease-8 DEPL-dShippedRelease-9 DEPL-dShippedRelease-10 DEPL-dShippedRelease-11 DEPL-dShippedRelease-15 DEPL-dShippedRelease-16 DEPL-dShippedRelease-17 DEPL-dShippedRelease-19 DEPL-dShippedRelease-20 DEPL-dShippedRelease-21 DEPL-dShippedRelease-22 DEPL-dShippedRelease-23 DEPL-dShippedRelease-24 DEPL-dShippedRelease-26 DEPL-dShippedRelease-27 DEPL-dShippedRelease-31 DEPL-dShippedRelease-66 DEPL-dShippedRelease-69 DEPL-dShippedRelease-102 DEPL-dShippedRelease-122 DEPL-dShippedRelease-125 DEPL-dShippedRelease-126 DEPL-dShippedRelease-128 DEPL-dShippedRelease-143 DEPL-dShippedRelease-179 |
| [2026-10-30-prompt-DEPL-dShippedRelease-1-spec-brief.md](../prompts/2026-10-30-prompt-DEPL-dShippedRelease-1-spec-brief.md) | research | DEPL-dShippedRelease-1 DEPL-dShippedRelease-2 DEPL-dShippedRelease-3 DEPL-dShippedRelease-4 DEPL-dShippedRelease-5 DEPL-dShippedRelease-6 DEPL-dShippedRelease-8 DEPL-dShippedRelease-9 DEPL-dShippedRelease-10 DEPL-dShippedRelease-11 DEPL-dShippedRelease-12 DEPL-dShippedRelease-13 DEPL-dShippedRelease-14 DEPL-dShippedRelease-15 DEPL-dShippedRelease-16 DEPL-dShippedRelease-17 DEPL-dShippedRelease-18 DEPL-dShippedRelease-19 DEPL-dShippedRelease-20 DEPL-dShippedRelease-21 DEPL-dShippedRelease-22 DEPL-dShippedRelease-23 DEPL-dShippedRelease-24 DEPL-dShippedRelease-25 DEPL-dShippedRelease-26 DEPL-dShippedRelease-27 DEPL-dShippedRelease-28 DEPL-dShippedRelease-29 DEPL-dShippedRelease-30 DEPL-dShippedRelease-31 |
| [2026-12-29-prompt-DEPL-dShippedRelease-7-1-prompt-writer.md](../prompts/2026-12-29-prompt-DEPL-dShippedRelease-7-1-prompt-writer.md) | log | — |
| [2026-12-29-prompt-DEPL-dShippedRelease-7-2-spec-writer.md](../prompts/2026-12-29-prompt-DEPL-dShippedRelease-7-2-spec-writer.md) | log | — |
| [2026-12-29-prompt-DEPL-dShippedRelease-7-build-brief.md](../prompts/2026-12-29-prompt-DEPL-dShippedRelease-7-build-brief.md) | research | — |
| [2026-12-29-prompt-DEPL-dShippedRelease-7-fold.md](../prompts/2026-12-29-prompt-DEPL-dShippedRelease-7-fold.md) | research | — |
| [2026-10-30-review-DEPL-dShippedRelease-1-spec-audit-round1.md](../reviews/2026-10-30-review-DEPL-dShippedRelease-1-spec-audit-round1.md) | spec-audit | DEPL-dShippedRelease-10 DEPL-dShippedRelease-21 DEPL-dShippedRelease-23 DEPL-dShippedRelease-31 DEPL-dShippedRelease-11 DEPL-dShippedRelease-12 DEPL-dShippedRelease-1 DEPL-dShippedRelease-2 DEPL-dShippedRelease-13 DEPL-dShippedRelease-4 DEPL-dShippedRelease-14 DEPL-dShippedRelease-15 DEPL-dShippedRelease-6 DEPL-dShippedRelease-27 DEPL-dShippedRelease-5 DEPL-dShippedRelease-30 DEPL-dShippedRelease-3 DEPL-dShippedRelease-25 DEPL-dShippedRelease-16 DEPL-dShippedRelease-20 DEPL-dShippedRelease-17 DEPL-dShippedRelease-28 DEPL-dShippedRelease-29 DEPL-dShippedRelease-18 DEPL-dShippedRelease-24 DEPL-dShippedRelease-8 DEPL-dShippedRelease-26 DEPL-dShippedRelease-19 DEPL-dShippedRelease-22 DEPL-dShippedRelease-9 |
| [2026-12-30-review-DEPL-dShippedRelease-1-closing-diff-review-area-a-round1.md](../reviews/2026-12-30-review-DEPL-dShippedRelease-1-closing-diff-review-area-a-round1.md) | diff-review | DEPL-dShippedRelease-1 DEPL-dShippedRelease-2 DEPL-dShippedRelease-3 DEPL-dShippedRelease-4 DEPL-dShippedRelease-5 DEPL-dShippedRelease-6 DEPL-dShippedRelease-8 DEPL-dShippedRelease-9 DEPL-dShippedRelease-10 DEPL-dShippedRelease-11 DEPL-dShippedRelease-12 DEPL-dShippedRelease-13 DEPL-dShippedRelease-14 DEPL-dShippedRelease-15 DEPL-dShippedRelease-16 DEPL-dShippedRelease-17 DEPL-dShippedRelease-18 DEPL-dShippedRelease-19 DEPL-dShippedRelease-20 DEPL-dShippedRelease-21 DEPL-dShippedRelease-22 DEPL-dShippedRelease-23 DEPL-dShippedRelease-24 DEPL-dShippedRelease-25 DEPL-dShippedRelease-26 DEPL-dShippedRelease-27 DEPL-dShippedRelease-28 DEPL-dShippedRelease-29 DEPL-dShippedRelease-30 DEPL-dShippedRelease-31 DEPL-dShippedRelease-49 DEPL-dShippedRelease-50 DEPL-dShippedRelease-51 DEPL-dShippedRelease-52 DEPL-dShippedRelease-53 DEPL-dShippedRelease-54 DEPL-dShippedRelease-55 DEPL-dShippedRelease-56 DEPL-dShippedRelease-57 DEPL-dShippedRelease-58 DEPL-dShippedRelease-59 DEPL-dShippedRelease-60 DEPL-dShippedRelease-61 DEPL-dShippedRelease-62 DEPL-dShippedRelease-63 DEPL-dShippedRelease-64 DEPL-dShippedRelease-65 DEPL-dShippedRelease-66 DEPL-dShippedRelease-67 DEPL-dShippedRelease-68 DEPL-dShippedRelease-69 DEPL-dShippedRelease-70 DEPL-dShippedRelease-71 DEPL-dShippedRelease-72 DEPL-dShippedRelease-73 DEPL-dShippedRelease-74 DEPL-dShippedRelease-75 DEPL-dShippedRelease-76 DEPL-dShippedRelease-77 DEPL-dShippedRelease-78 DEPL-dShippedRelease-79 DEPL-dShippedRelease-80 DEPL-dShippedRelease-81 DEPL-dShippedRelease-82 DEPL-dShippedRelease-83 DEPL-dShippedRelease-84 DEPL-dShippedRelease-85 DEPL-dShippedRelease-86 DEPL-dShippedRelease-87 DEPL-dShippedRelease-88 DEPL-dShippedRelease-89 DEPL-dShippedRelease-90 DEPL-dShippedRelease-91 DEPL-dShippedRelease-92 DEPL-dShippedRelease-93 DEPL-dShippedRelease-94 DEPL-dShippedRelease-95 DEPL-dShippedRelease-96 DEPL-dShippedRelease-97 DEPL-dShippedRelease-98 DEPL-dShippedRelease-99 DEPL-dShippedRelease-100 DEPL-dShippedRelease-101 DEPL-dShippedRelease-102 DEPL-dShippedRelease-103 DEPL-dShippedRelease-104 DEPL-dShippedRelease-105 DEPL-dShippedRelease-106 DEPL-dShippedRelease-108 DEPL-dShippedRelease-109 DEPL-dShippedRelease-110 DEPL-dShippedRelease-111 DEPL-dShippedRelease-112 DEPL-dShippedRelease-113 DEPL-dShippedRelease-114 DEPL-dShippedRelease-115 DEPL-dShippedRelease-116 DEPL-dShippedRelease-117 DEPL-dShippedRelease-118 DEPL-dShippedRelease-119 DEPL-dShippedRelease-120 DEPL-dShippedRelease-121 DEPL-dShippedRelease-122 DEPL-dShippedRelease-123 DEPL-dShippedRelease-124 DEPL-dShippedRelease-125 DEPL-dShippedRelease-126 DEPL-dShippedRelease-127 DEPL-dShippedRelease-128 DEPL-dShippedRelease-129 DEPL-dShippedRelease-130 DEPL-dShippedRelease-131 DEPL-dShippedRelease-132 DEPL-dShippedRelease-133 DEPL-dShippedRelease-134 DEPL-dShippedRelease-135 DEPL-dShippedRelease-136 DEPL-dShippedRelease-137 DEPL-dShippedRelease-138 DEPL-dShippedRelease-140 DEPL-dShippedRelease-141 DEPL-dShippedRelease-142 DEPL-dShippedRelease-143 DEPL-dShippedRelease-144 DEPL-dShippedRelease-145 |
| [2026-12-30-review-DEPL-dShippedRelease-1-closing-diff-review-area-b-round1.md](../reviews/2026-12-30-review-DEPL-dShippedRelease-1-closing-diff-review-area-b-round1.md) | diff-review | DEPL-dShippedRelease-1 DEPL-dShippedRelease-2 DEPL-dShippedRelease-3 DEPL-dShippedRelease-4 DEPL-dShippedRelease-5 DEPL-dShippedRelease-6 DEPL-dShippedRelease-8 DEPL-dShippedRelease-9 DEPL-dShippedRelease-10 DEPL-dShippedRelease-11 DEPL-dShippedRelease-12 DEPL-dShippedRelease-13 DEPL-dShippedRelease-14 DEPL-dShippedRelease-15 DEPL-dShippedRelease-16 DEPL-dShippedRelease-17 DEPL-dShippedRelease-18 DEPL-dShippedRelease-19 DEPL-dShippedRelease-20 DEPL-dShippedRelease-21 DEPL-dShippedRelease-22 DEPL-dShippedRelease-23 DEPL-dShippedRelease-24 DEPL-dShippedRelease-25 DEPL-dShippedRelease-26 DEPL-dShippedRelease-27 DEPL-dShippedRelease-28 DEPL-dShippedRelease-29 DEPL-dShippedRelease-30 DEPL-dShippedRelease-31 DEPL-dShippedRelease-49 DEPL-dShippedRelease-50 DEPL-dShippedRelease-51 DEPL-dShippedRelease-52 DEPL-dShippedRelease-53 DEPL-dShippedRelease-54 DEPL-dShippedRelease-55 DEPL-dShippedRelease-56 DEPL-dShippedRelease-57 DEPL-dShippedRelease-58 DEPL-dShippedRelease-59 DEPL-dShippedRelease-60 DEPL-dShippedRelease-61 DEPL-dShippedRelease-62 DEPL-dShippedRelease-63 DEPL-dShippedRelease-64 DEPL-dShippedRelease-65 DEPL-dShippedRelease-66 DEPL-dShippedRelease-67 DEPL-dShippedRelease-68 DEPL-dShippedRelease-69 DEPL-dShippedRelease-70 DEPL-dShippedRelease-71 DEPL-dShippedRelease-72 DEPL-dShippedRelease-73 DEPL-dShippedRelease-74 DEPL-dShippedRelease-75 DEPL-dShippedRelease-76 DEPL-dShippedRelease-77 DEPL-dShippedRelease-78 DEPL-dShippedRelease-79 DEPL-dShippedRelease-80 DEPL-dShippedRelease-81 DEPL-dShippedRelease-82 DEPL-dShippedRelease-83 DEPL-dShippedRelease-84 DEPL-dShippedRelease-85 DEPL-dShippedRelease-86 DEPL-dShippedRelease-87 DEPL-dShippedRelease-88 DEPL-dShippedRelease-89 DEPL-dShippedRelease-90 DEPL-dShippedRelease-91 DEPL-dShippedRelease-92 DEPL-dShippedRelease-93 DEPL-dShippedRelease-94 DEPL-dShippedRelease-95 DEPL-dShippedRelease-96 DEPL-dShippedRelease-97 DEPL-dShippedRelease-98 DEPL-dShippedRelease-99 DEPL-dShippedRelease-100 DEPL-dShippedRelease-101 DEPL-dShippedRelease-102 DEPL-dShippedRelease-103 DEPL-dShippedRelease-104 DEPL-dShippedRelease-105 DEPL-dShippedRelease-106 DEPL-dShippedRelease-108 DEPL-dShippedRelease-109 DEPL-dShippedRelease-110 DEPL-dShippedRelease-111 DEPL-dShippedRelease-112 DEPL-dShippedRelease-113 DEPL-dShippedRelease-114 DEPL-dShippedRelease-115 DEPL-dShippedRelease-116 DEPL-dShippedRelease-117 DEPL-dShippedRelease-118 DEPL-dShippedRelease-119 DEPL-dShippedRelease-120 DEPL-dShippedRelease-121 DEPL-dShippedRelease-122 DEPL-dShippedRelease-123 DEPL-dShippedRelease-124 DEPL-dShippedRelease-125 DEPL-dShippedRelease-126 DEPL-dShippedRelease-127 DEPL-dShippedRelease-128 DEPL-dShippedRelease-129 DEPL-dShippedRelease-130 DEPL-dShippedRelease-131 DEPL-dShippedRelease-132 DEPL-dShippedRelease-133 DEPL-dShippedRelease-134 DEPL-dShippedRelease-135 DEPL-dShippedRelease-136 DEPL-dShippedRelease-137 DEPL-dShippedRelease-138 DEPL-dShippedRelease-140 DEPL-dShippedRelease-141 DEPL-dShippedRelease-142 DEPL-dShippedRelease-143 DEPL-dShippedRelease-144 DEPL-dShippedRelease-145 |
| [2026-12-30-review-DEPL-dShippedRelease-1-closing-diff-review-area-c-round1.md](../reviews/2026-12-30-review-DEPL-dShippedRelease-1-closing-diff-review-area-c-round1.md) | diff-review | DEPL-dShippedRelease-1 DEPL-dShippedRelease-2 DEPL-dShippedRelease-3 DEPL-dShippedRelease-4 DEPL-dShippedRelease-5 DEPL-dShippedRelease-6 DEPL-dShippedRelease-8 DEPL-dShippedRelease-9 DEPL-dShippedRelease-10 DEPL-dShippedRelease-11 DEPL-dShippedRelease-12 DEPL-dShippedRelease-13 DEPL-dShippedRelease-14 DEPL-dShippedRelease-15 DEPL-dShippedRelease-16 DEPL-dShippedRelease-17 DEPL-dShippedRelease-18 DEPL-dShippedRelease-19 DEPL-dShippedRelease-20 DEPL-dShippedRelease-21 DEPL-dShippedRelease-22 DEPL-dShippedRelease-23 DEPL-dShippedRelease-24 DEPL-dShippedRelease-25 DEPL-dShippedRelease-26 DEPL-dShippedRelease-27 DEPL-dShippedRelease-28 DEPL-dShippedRelease-29 DEPL-dShippedRelease-30 DEPL-dShippedRelease-31 DEPL-dShippedRelease-49 DEPL-dShippedRelease-50 DEPL-dShippedRelease-51 DEPL-dShippedRelease-52 DEPL-dShippedRelease-53 DEPL-dShippedRelease-54 DEPL-dShippedRelease-55 DEPL-dShippedRelease-56 DEPL-dShippedRelease-57 DEPL-dShippedRelease-58 DEPL-dShippedRelease-59 DEPL-dShippedRelease-60 DEPL-dShippedRelease-61 DEPL-dShippedRelease-62 DEPL-dShippedRelease-63 DEPL-dShippedRelease-64 DEPL-dShippedRelease-65 DEPL-dShippedRelease-66 DEPL-dShippedRelease-67 DEPL-dShippedRelease-68 DEPL-dShippedRelease-69 DEPL-dShippedRelease-70 DEPL-dShippedRelease-71 DEPL-dShippedRelease-72 DEPL-dShippedRelease-73 DEPL-dShippedRelease-74 DEPL-dShippedRelease-75 DEPL-dShippedRelease-76 DEPL-dShippedRelease-77 DEPL-dShippedRelease-78 DEPL-dShippedRelease-79 DEPL-dShippedRelease-80 DEPL-dShippedRelease-81 DEPL-dShippedRelease-82 DEPL-dShippedRelease-83 DEPL-dShippedRelease-84 DEPL-dShippedRelease-85 DEPL-dShippedRelease-86 DEPL-dShippedRelease-87 DEPL-dShippedRelease-88 DEPL-dShippedRelease-89 DEPL-dShippedRelease-90 DEPL-dShippedRelease-91 DEPL-dShippedRelease-92 DEPL-dShippedRelease-93 DEPL-dShippedRelease-94 DEPL-dShippedRelease-95 DEPL-dShippedRelease-96 DEPL-dShippedRelease-97 DEPL-dShippedRelease-98 DEPL-dShippedRelease-99 DEPL-dShippedRelease-100 DEPL-dShippedRelease-101 DEPL-dShippedRelease-102 DEPL-dShippedRelease-103 DEPL-dShippedRelease-104 DEPL-dShippedRelease-105 DEPL-dShippedRelease-106 DEPL-dShippedRelease-108 DEPL-dShippedRelease-109 DEPL-dShippedRelease-110 DEPL-dShippedRelease-111 DEPL-dShippedRelease-112 DEPL-dShippedRelease-113 DEPL-dShippedRelease-114 DEPL-dShippedRelease-115 DEPL-dShippedRelease-116 DEPL-dShippedRelease-117 DEPL-dShippedRelease-118 DEPL-dShippedRelease-119 DEPL-dShippedRelease-120 DEPL-dShippedRelease-121 DEPL-dShippedRelease-122 DEPL-dShippedRelease-123 DEPL-dShippedRelease-124 DEPL-dShippedRelease-125 DEPL-dShippedRelease-126 DEPL-dShippedRelease-127 DEPL-dShippedRelease-128 DEPL-dShippedRelease-129 DEPL-dShippedRelease-130 DEPL-dShippedRelease-131 DEPL-dShippedRelease-132 DEPL-dShippedRelease-133 DEPL-dShippedRelease-134 DEPL-dShippedRelease-135 DEPL-dShippedRelease-136 DEPL-dShippedRelease-137 DEPL-dShippedRelease-138 DEPL-dShippedRelease-140 DEPL-dShippedRelease-141 DEPL-dShippedRelease-142 DEPL-dShippedRelease-143 DEPL-dShippedRelease-144 DEPL-dShippedRelease-145 |

<!-- /gen:spec-records -->

## 1. Goal

`gap-deploy-04`: adopter currency is unwatched, receipts sat 990 commits behind after six days,
`update` is pull-only and nothing reads an adopter from gov. This unit gives each adopter a cadence
program, `kits.currency`, that counts the releases its receipt is behind gov's remote tag list and
acts on it as `currency.on-behind` says, and gives gov a cadence program, `kits.adopters`, that reads
each register row's committed receipt and reports it, offers an update or records it as
`deploy.currency` says. Both run on `kits.host` per `kits.watch-cadence`, and a read that fails is
`unverified`, never green.

## 2. Scope (IN)

Build-run preconditions this unit calls and does not build, each landed at `04fefcde5c`: `tools/runtime/points.toml`, `point.cadence-items`, `cadence.py` and `hosts.py`
(TOOL-dWellOiledMachine-13 S1 to S6 and S8, -59 S1 to S3 and S8); `raise_owner_item` and `OWNER_ITEM_KINDS`
(TOOL-dWellOiledMachine-48 S1); `read_secret_ref` (TOOL-dWellOiledMachine-17 S4); the item schema and
`check_program` in `tools/loop/` (TOOL-dDeclaredLoop-12 S1, S3); the `[[command]]` row and `new command`
(TOOL-dDeclaredLoop-6 S3); the record-kind registry and `record_kinds.py new` (TOOL-dTotalRecall-1 S9,
-18 S1); `build_step_env` and `derive_pending_steps` (TOOL-dSafePassage-7 S1, -2 S1); the journal
`govkit/shim-calls.jsonl` (TOOL-dSafePassage-6 §4); `resolve_kit_dir`'s inline block, already gated. The
sibling units its Edges name are unbuilt and ordered before it.

- **S1** — The probe block. `tools/lib/remote_probe.py` is the canonical home of
  `read_remote_refs(remote, *patterns, symref=False, cwd=None, timeout=20)`, which runs `git ls-remote`
  bounded and with `GIT_TERMINAL_PROMPT=0`, and returns `(rows, why)`: `rows` a list of `(sha, ref)`
  with `why` empty, or `rows` `None` with `why` naming the cause, beside `derive_release_rows(rows)`,
  which keeps the annotated tags matching `RELEASE_TAG_RE`, unit 3's `TAG_RE` moved here so one grammar
  reaches a tree with no govkit, ordered by (date, `<n>`). It is the second instance of the read
  inside `tools/govkit/govkit.py#resolve_measurer_currency`, its spawn and its parse,
  so `[reuse]` extracts it. It is carried inline between `# >>> remote_probe_py -- canonical copy:
  remote_probe.py in the gov lib dir (byte-identical; gated)` and `# <<< remote_probe_py`, the shape of
  `remote_ladder_py` there, in `tools/govkit/govkit.py`, `tools/govkit/kit_release.py` and
  `tools/run-gates/check_currency.py`. Its parity row is one `[[inline]]` table of `tools/lib/kit.toml`, which
  `tools/lib/resolve-python.test.sh` reads its rows from, and that suite gains the comment that names the block. The
  engine, `tools/govkit/govkit.py`, also carries `run_tree_kill_py` and `run_bounded_py`, so a remote that hangs
  cannot outlast the bound. `resolve_measurer_currency`
  and `read_remote_tip` (DEPL-dShippedRelease-31 S3, factored from the same read) go through it, the
  first keeping every verdict word and its memo. Observed by AC12.
- **S2** — `kits.currency`, the verb `python check_currency.py measure [--now <utc>]` in the new
  `tools/run-gates/check_currency.py`, which needs no gov checkout, the rule `tools/run-gates/check-receipt.py`
  states for itself. `measure_currency(root, now)` reads the receipt through `read_receipt_release`
  (DEPL-dShippedRelease-25 S7, `tools/run-gates/receipt_fields.py` beside it), reads gov's tags from the receipt's `source_remote` with
  `read_remote_refs(source_remote, "refs/tags/gov/v*")`, orders them with `derive_release_rows`, the
  adopter's form of `read_release_tags` (DEPL-dShippedRelease-3 S1), which needs a gov checkout, and
  derives one verdict of §4 "The verdicts". Under
  `release-tag` the figure is the tags newer than `release`; under `any-commit`, the tags dated after the
  UTC day of the commit that last changed the receipt, and `unverified` where the clone is shallow and that
  commit is its cut, by §8 F5. Observed by AC1, AC2, AC4, AC5 and AC6.
- **S3** — The currency record (`record-kind.currency`), `write_currency_record(root, rec)`: one JSON
  file `<git-common-dir>/govkit/currency/<HEAD sha>.json`, keyed by HEAD SHA, shape in §4 "Data
  model", written atomically, never in the working tree and never committed (§8 F1). A row in
  `tools/memory-tree/record-kinds.toml` through `record_kinds.py new currency --tag record.currency
  --writer check_currency.py --check <the S5 leg> --form generated --layer layer.flow --lifecycle
  current-state --readers-none "<reason>" --purpose "<line>"`, its `--home`
  `<git-common-dir>/govkit/currency/*.json`, a form TOOL-dTotalRecall-18 S1 admits. The leg is declared first,
  since the factory refuses a check no leg carries. Observed by AC1
  and AC13.
- **S4** — The action past the bound. `derive_on_behind_route(verdict, root)` answers the route and acts on
  nothing: `none` within `currency.max-behind` and where the count is not known, and over it the value of
  `currency.on-behind`, each read by the kit's landed `tools/run-gates/verdict_backends.py#read_policy_value` through a module constant holding the key's
  name: `note` prints
  one line; `owner-item` has `write_behind_item(root, newest)` raise one owner item of the new kind `currency-behind` through `python
  owner_items.py raise currency-behind kitsCurrency --option update --option wait --recommend update
  --key <newest tag>`, found through `resolve_kit_dir("runtime", "owner_items.py", here)`, so a second
  run at the same newest tag is the mailbox's duplicate, the slug in letters alone (§8 F7); `red` raises nothing and leaves the record
  for S5's leg. A raise that failed names its cause and exits 1, so the cadence asks again and an owner nobody
  asked never reads as a clean run; an absent runtime kit prints `currency — owner item not raised: no runtime
  kit` and exits 0. Observed by AC2 and AC3.
- **S5** — The leg. `check_currency_leg(root)`, `python check_currency.py --leg`, reads the record for
  HEAD, else the nearest ancestor's, offline. It runs only under `currency.on-behind = "red"`, printing
  `currency — not armed: currency.on-behind is <value>` and exiting 0 under any other value it read, and it reds
  as a dead probe where `currency.on-behind` does not read, since a gate whose arming is unread has not
  passed. Armed, it grades the record's count against `currency.max-behind` as it is now, not the verdict of the
  day it was measured, and reds over it, passes a `source` record as "source, 0 behind", and reds on no
  record or an `unverified` one as a dead probe. A receipt-free tree prints `not installed: no receipt,
  currency unmeasured` and exits 0. A `[[gate_leg]]` row `currency (releases behind gov)` in
  `tools/run-gates/kit.toml`, through `leg_factory.py new --kit run-gates`, with the `--purpose`, `--tests`,
  `--enforces` and `--stage` it demands, `subject = "repo"`, `guard = []`. An adopter's row runs `--leg`. Gov's
  own count is always none, so `--leg` there would grade nothing: gov's row, rendered into
  `tools/gate-legs.json`, runs `--selftest`, the planted cases, by the row's `[gate_leg.gov]` sub-table. Observed by AC3 and AC7.
- **S6** — What only the adopter can read. `measure` counts the journal where the forwarders write it,
  `git rev-parse --git-path govkit/shim-calls.jsonl`, the working tree's own git directory and not the common
  one, through `read_shim_calls(root)` into the record's `shim_calls`, and the receipt's `steps` rows not
  `applied` into `steps_unapplied`. The journal is under the git directory (TOOL-dSafePassage-6 §8 F3),
  which no remote read reaches, so gov's `adopters` record states `shim_calls: unread`, deviation 252
  of DEPL-dShippedRelease-25; gov alone holds the declared steps, so `steps-pending` is its figure and
  `steps_unapplied` the adopter's. Observed by AC11.
- **S7** — `kits.adopters`, `python adopter_reading.py read [--key <key>]` in the new
  `tools/govkit/adopter_reading.py`. For each row of `read_adopter_rows(root)` (DEPL-dShippedRelease-31
  S2, I6's `adopter_rows`), `read_adopter_reading(row, tags, scratch)` reads the committed receipt at
  the row's `remote` and `branch` through `load_committed_receipt` (§4 "The remote read"), and fills
  the record's fields, §4 "Data model". The `tags` are `read_published_tags` after `read_remote_state`, both of
  `tools/govkit/kit_release.py`: gov's releases as its remote has them, since a clone that did not fetch lists
  too few and an adopter that is behind would read level, and a dead remote of gov refuses the run. `behind`
  per kit is `derive_kit_deltas`, of the same file, of each step of the span, which calls
  `resolve_entry_version_at` (`tools/govkit/govkit.py`) at both ends; the span under `any-commit` is §8 F5's.
  `steps-pending` is the first of the pair `derive_pending_steps` returns. A row whose `registered` is false has
  the `reading` `unregistered` and fetches nothing; a remote or a receipt it cannot read reads `unverified`. Observed by AC8 and AC10.
- **S8** — The route, `derive_adopter_route(reading, value, row)`, as `deploy.currency` says, §4 "The
  route": `pull-and-watch` reports, `push-branches` runs `kits.offer` for the row, `pull-only` records
  only. With no offer program the route is recorded and the record's `why` says that it is not installed. The
  value is one gov policy value read with `read_policy_value("deploy.currency", root)` of
  `tools/govkit/govkit.py`, its first element, and
  `push-branches` offers only a row whose `grant` reads `branch-push`, so an adopter consents by its row
  (§8 F2). `write_adopter_record(key, rec)` keeps the readings on the ref `refs/gov/adopters/<key>`
  (DEPL-dShippedRelease-31 S4) through `write_gov_ref` and `build_gov_commit` (TOOL-dPlacedRequest-11 S1,
  S2), run in a bash child that sources `tools/lib/gov-ref.sh` and `tools/lib/gov-feed.sh`, which gov's tree
  holds as this kit's does, with `GOVREF_DOOR` naming the memory-tree kit's `gov_record.py door`, since the writer
  refuses a ref with no door wired, parented on the tip, so a second node reads it. A reading equal to the tip's,
  its `receipt-sha` aside, writes no commit, and a changed one writes one over it. A report raises
  one owner item of the new kind `adopter-behind` over `currency.max-behind`, posted under `kitsAdopters` and keyed
  `<key> <newest tag>`. Observed by AC10.
- **S9** — The cadence. Two `[[adapter]]` rows at `point.cadence-items` in `tools/runtime/points.toml`:
  `kits-currency`, `run = ["{python}", "{tool}", "tick"]`, and `kits-adopters`, the same with `adopters`, each
  with `kit = "run-gates"` and `anchor = "check_currency.py"`, the tokens DEPL-dShippedRelease-3 S8 has the tick
  fill, and `tenancy`, `retention`, `region` and `grant` as `points.py check` demands. `adopters` is a dispatcher that resolves `adopter_reading.py` through `resolve_kit_dir("govkit",
  "adopter_reading.py", here)` and prints `kits.adopters — not installed: no adopter register here` where
  it is absent, because the row ships to every adopter and govkit does not. Each carries `host-key =
  "kits.host"`, `period-key = "kits.watch-cadence"` in place of a `period` (TOOL-dWellOiledMachine-59
  S8), and `events = []`, so the tick keys each row's period by that key's value, `daily`, `weekly` or
  `every-session`, the last by `GOV_SESSION_ID` (TOOL-dWellOiledMachine-13 S8), which
  DEPL-dShippedRelease-3 S7's `session-tick.sh` sets before its tick, §4 "The cadence". The program
  states the `kits.host` and `kits.watch-cadence` values it ran under on the record, read as S4 reads its keys.
  Observed by AC8 and AC9.
- **S10** — The rows. `[[item]]` rows `item.kits.currency` and `item.kits.adopters` in
  `tools/loop/loop.toml`, §4 "The items"; `[[command]]` rows by `new command`, a verb being one tag segment, each `terminal = true`:
  `currency`, `run` `check_currency.py`, in `tools/run-gates/kit.toml`, and `adopters`, `run`
  `adopter_reading.py`, in the govkit descriptor (DEPL-dShippedRelease-21); `currency-behind` and `adopter-behind` in `OWNER_ITEM_KINDS`. Observed by AC13.
- **S11** — The catalogue rows of `tools/policy/catalogue.toml` for the keys this unit carries gain `summary`
  and `usage`; their `allowed` and `default` stay as written, and `python
  tools/policy/policy.py lists --write` drains their names from
  `tools/policy/unsummarised-keys.txt`. `help/reference/policy.md` re-renders with each key's anchor, so each
  `policy:` row leaves `memory/project/docs-undocumented.txt`, which `tools/govkit/docs_leg.py` reds while it
  stays. Observed by AC14.
- **S12** — The page `help/currency.md`, linked from `help/README.md`: what the two programs read, each
  value of the five keys, what `unverified` means, and how to run `measure` before the leg in a CI job.
  Observed by AC15.

## 3. Non-goals (OUT)

- The register's rows, the `adopters` kind's row, the registration verb and `read_adopter_rows`:
  DEPL-dShippedRelease-31.
- `release`, `source_remote` and `read_receipt_release`: DEPL-dShippedRelease-25.
- The cut, the tag and `read_release_tags`: DEPL-dShippedRelease-3.
- `kits.offer`'s run: DEPL-dShippedRelease-16. This unit calls it and writes the route.
- The `session-start` host row and its hook: DEPL-dShippedRelease-3 S7 registers them (the brief's C10);
  this unit reads the row, and the hook's tick runs this unit's rows.
- A per-kit distance in the adopter's own record: §8 F3.
- A fetch of gov's objects into an adopter. `measure` reads an advertisement and nothing else.

### Edges

- **consumes-from** `DEPL-dShippedRelease-31` — `read_adopter_rows`, I6's `adopter_rows`, the one register reader S7 walks, with `registered`, the rows' `remote`, `branch` and `grant`, and the `adopters` record's home
- **consumes-from** `DEPL-dShippedRelease-3` — `read_release_tags`, whose order S2 counts in and whose rows S7 counts over through `read_remote_state` and `read_published_tags`, and `session-start`, the default host S9 reads
- **consumes-from** `DEPL-dShippedRelease-10` — S13's `kits` program segment, which holds `item.kits.currency` and `item.kits.adopters` at `step = "none"` and admits their route target `end`
- **consumes-from** `DEPL-dShippedRelease-25` — `read_receipt_release`, the receipt's `release`, `source_remote` and `install_from`, without which "releases behind" is undefined
- **hands-off** `DEPL-dShippedRelease-16` — `adopter_reading.py`, whose route runs `kits.offer` for one row and whose `load_committed_receipt` credential path S4 of that unit reuses
- **consumes-from** external — TOOL-dWellOiledMachine-13, -17, -48 and -59, TOOL-dDeclaredLoop-6 and -12, TOOL-dTotalRecall-1 and -18, TOOL-dSafePassage-2, -6 and -7, each landed at `04fefcde5c`
- **consumes-from** external — TOOL-dWellOiledMachine-13 S8's period `every-session` and -59 S8's `period-key`, the session period S9's rows read, and TOOL-dLinkedLibrary-8 S13's route target `end`, `ROUTE_END`
- **hands-off** `DEPL-dShippedRelease-78` — the inline block, the helper's spelling, currency's bound and its rows, which the minors batch repairs (review ids 8, 12, 16, 36, 50, 53, 62, 63, 69, 103)

## 4. Design

### Evidence

Read at `04fefcde5c`.

- `tools/govkit/govkit.py#resolve_measurer_currency` is govkit's one `ls-remote` read of a remote's
  state, with the rule that a dead probe is `unverified`. `tools/govkit/census.py` needs an adopter
  checkout, so it is shape reference only.
- `tools/run-gates/check-receipt.py` reads the receipt with no gov checkout; its leg is
  `receipt sync (installed files match the receipt)`. `run-gates` is engine `**`, so a new file ships.
- `tools/govkit/adopters.toml` holds its rows with `key` and `names` only, one with no `key`, until
  DEPL-dShippedRelease-31 S1, and arm 10 of `tools/govkit/govkit.py#selfcheck` reads it. It sits under the govkit exemption, so nothing there ships.
- Each key this unit carries has its row in `tools/policy/catalogue.toml` with no `summary`, and its name on
  `tools/policy/unsummarised-keys.txt`.
- A record home may be `<git-common-dir>/<glob>` (TOOL-dTotalRecall-18 §4), and the reader-coverage
  arm counts a call whose first argument is the key literal or any argument a module constant holding it
  (`tools/policy/check_policy.py#scan_reader_keys`).
- A kit may not import a sibling kit, and `tools/run-gates/` holds its own policy read,
  `verdict_backends.py#read_policy_value(repo, key)`: `policy.py get <key>` found through `resolve_kit_dir`,
  `(None, "")` with no policy kit, where `check_currency.py` takes the catalogue default with a notice. Its
  neighbours pass the key as a module constant.

### Data model

```json
{"schema": 1, "head": "<HEAD sha>", "at": "<utc>", "host": "<kits.host value>",
 "watch": "<kits.watch-cadence value>",
 "verdict": "level|within|over|source|unverified", "behind": 3,
 "release": "<receipt release or null>", "newest": "<newest tag or null>",
 "install_from": "release-tag|any-commit|source", "kits": ["<id>"], "shim_calls": 0,
 "steps_unapplied": 0, "reason": "<why, on unverified>"}
```

`behind` is `null` on `unverified` and `source`. `kits` lists the receipt's kits (§8 F3).

The `adopters` record holds DEPL-dShippedRelease-31 §4's six fields, `key`, `release`, `receipt-sha`,
`behind`, `steps-pending` and `reading`, with `behind` a map of kit to the releases in the span that
moved its version, and adds `releases` (the span's length, which the route and `currency.max-behind`
read), `route`, `why`, the cause of an `unverified` reading or of a route not taken, and `shim_calls`, always
`unread`. DEPL-dShippedRelease-16 and -20 add `offer`, `order`
and `orders_open`.

### The verdicts

| Verdict | When | Green at the leg |
|---|---|---|
| `source` | `read_receipt_release` answers `install_from` `source` (DI-1), or the receipt's `mode` is `source`, read with no remote call | yes, "source, 0 behind" |
| `level` | `behind` is 0 | yes |
| `within` | `behind` is at or under `currency.max-behind` | yes |
| `over` | `behind` is above it | no |
| `unverified` | no receipt field to count from, the remote did not answer, it lists no release tag, the receipt's `release` is not in its list, or, under `any-commit`, the clone is shallow and the commit that last changed the receipt is its cut | no, a dead probe |

An empty tag list is `unverified`, never `level`: zero tags and zero behind cannot be told apart
(`[gate]`). While no tag exists, every adopter reads `unverified` with that reason, which is the truth.

### The remote read

`load_committed_receipt(row, scratch)` makes a bare repository under `scratch`, runs `git fetch --depth=1
--no-tags <remote> refs/heads/<branch>` there under `build_step_env(scratch)`, and returns the parsed
`FETCH_HEAD:.governance/install.json` with the fetched SHA. A shallow fetch is the one read every host
serves; `git archive --remote` is not (§4 "Alternatives rejected"). `build_step_env` empties the
environment and the credential helper. A register row holds a scope and never a value
(DEPL-dShippedRelease-31 S1), so the secret's reference is derived, `adopter-<key>`. Every `https` row gets
one helper back, `credential.helper=!<python> -I <this file> credential adopter-<key> <secret home> <host>`,
the home `runtime.secret-home`'s value and the host the row's own, set through `GIT_CONFIG_COUNT`. It is
attached whether or not the reference resolves, since only the helper may ask that. It answers for that host
over `https` alone: git asks a helper for the host it was redirected to, so an unbound one could hand an
adopter's secret to another host. The value crosses to git over the helper's stdout and never by argv,
environment or file: `read_secret_ref` runs inside that helper process. Under a home of `env-injected` it
answers nothing, the emptied environment holding no secret. An unresolved reference reads anonymously, which
a public remote serves and a private one refuses as `unverified`.

### The route

| `deploy.currency` | `level`, `within` | `over` | `unverified` |
|---|---|---|---|
| `pull-and-watch` (default) | reported | reported, one `adopter-behind` item | reported, one item |
| `push-branches`, `grant` is `branch-push` | reported | `kits.offer`, once per release over the whole ref; recorded, with its `why`, where it is not installed | reported, one item, never offered |
| `push-branches`, `grant` is `read` | reported | reported, one item, reason `read grant` | reported, one item |
| `pull-only` | recorded | recorded | recorded |

An `unregistered` row is recorded under every value and raises nothing. "Reported" is one line on the tick's output and `route = reported` on the record. An offer
of the release on any record of the ref, not on its tip alone, stops a second, so neither a daily tick nor
one failed read after an offer pushes the branch again.

### The cadence

The row's `period-key` gives its period: `daily` one run a day, `weekly` one an ISO week, and
`every-session` one per `GOV_SESSION_ID`, each witnessed by the period lease (TOOL-dWellOiledMachine-13
S6, S8). `tick` measures whenever the tick runs it, so the program holds no cadence rule of its own.

### The items

```toml
[[item]]
tag = "item.kits.currency"
step = "none"
actor = "command:kits.currency"
needs = []
inputs = ["layer.distribution:the receipt and gov's remote tag list"]
allowance = "the git common directory's currency record"
returns = "record-kind.currency"
outcomes = ["within", "over", "unverified"]
witness = { class = "history", by = "the currency record, keyed by HEAD SHA" }
owner = "dShippedRelease"
routes = { within = "end", over = "end", unverified = "end" }
```

`routes` is inline, never a table, since the tag index reads each row as one span.
`item.kits.adopters` has the same shape: actor `command:kits.adopters`, `returns =
"record-kind.adopters"`, `outcomes = ["reported", "offered", "recorded", "unverified"]`, `offered =
"stand-in:{prefix}/govkit/adopter_reading.py"` until DEPL-dShippedRelease-16 declares `item.kits.offer` and
re-points it (§8 F8), and the rest `end`, witness "the adopter record, per release", the row's own words, a record being
written where the reading changed (S8). `step = "none"`
and the target `end` are §8 F6's: the `kits` segment that holds a step-less `item.kits.*` row is
DEPL-dShippedRelease-10 S13's, and the target `end` is TOOL-dLinkedLibrary-8 S13's `ROUTE_END`.

### Inventory

Minted: `tools/lib/remote_probe.py` with `read_remote_refs`, `derive_release_rows` and `RELEASE_TAG_RE`;
the parity marker `remote_probe_py`;
`tools/run-gates/check_currency.py` with `measure_currency`, `write_currency_record`,
`read_currency_record`, `derive_on_behind_route`, `check_currency_leg` and `read_shim_calls`, its verbs `measure`, `tick`, `adopters`, `--leg`, `--selftest`, `--fixture`, `--plant`;
`tools/govkit/adopter_reading.py` with `read_adopter_reading`, `load_committed_receipt`,
`derive_adopter_route`, `write_adopter_record`, its verbs `read`, `credential`, `--fixture`, `--plant`;
the owner-item kinds `currency-behind`, `adopter-behind` and the program slugs `kitsCurrency`, `kitsAdopters`
they post under; the leg `currency (releases behind gov)`.
Naming cell `py.function`: each OK by `python tools/lexicon/lexicon.py --suggest <name> --as
py.function` at `5d1c82ac`; `route_*` and `fetch_*` were asked first and refused, so the names above
are the ones the lexicon admits.

### Migration

Additive. A receipt below schema 5 has no `source_remote`, so `measure` reads `unverified` with that
reason until DEPL-dShippedRelease-25's step runs, unless its `mode` is `source` (Rollout). No conf or receipt field changes here.

### Rollout

Landing arms nothing until a `session-start` host row exists and a release tag does. Gov's own receipt
is in source mode and below schema 5, where `read_receipt_release` answers `any-commit` and no address. So
both programs read `source` on `install_from` `source` or on `mode` `source`, the test `check_currency.py`
holds as `test_source_receipt`, and gov's tick reads `source`.

### Files touched (estimate)

- `tools/lib/remote_probe.py` (new), `tools/lib/kit.toml`, `tools/lib/resolve-python.test.sh`: S1
- `tools/govkit/govkit.py`: S1, the inline blocks and the re-point
- `tools/run-gates/check_currency.py` (new), `tools/run-gates/kit.toml`: S2 to S6, S9, S10
- `tools/gate-legs.json`: rendered by `tools/run-gates/leg_factory.py` from the declaration
- `tools/run-gates/ceiling-evidence.txt`: the new leg's first clean reading
- `tools/govkit/kit_release.py`: S1
- `tools/govkit/adopter_reading.py` (new), `tools/govkit/selftest.py`: S7, S8
- `tools/govkit/kit.toml`: S10's `[[command]]` row (DEPL-dShippedRelease-21's descriptor)
- `tools/runtime/points.toml`, `tools/runtime/owner_items.py`: S9, S10
- `tools/loop/loop.toml`: S10
- `tools/memory-tree/record-kinds.toml`: S3
- `tools/policy/catalogue.toml`, `tools/policy/unsummarised-keys.txt`, `help/reference/policy.md`,
  `memory/project/docs-undocumented.txt`: S11
- `tools/run-gates/README.md`, `help/currency.md` (new), `help/README.md`: S12
- `tools/memory-tree/HYGIENE.template.md` and its render `memory/HYGIENE.md`: S3, the record kind's row
- `tools/govkit/subject-pins.tsv`, `memory/map/features/run-gates.md`: S5, the leg's pin and the dossier's claim
- `tools/govkit/usage.toml`: the usage rows of the two programs
- `help/runtime.md`, `help/loop.md`, `tools/runtime/README.md`, `tools/loop/README.md`: S9, S10, the lists of
  cadence rows and of `kits` items this unit made false

### Alternatives rejected

- **`git archive --remote` for the receipt.** Rejected by a read of research-distribution-b `:125`, which
  proposes the shallow fetch, and because GitHub's smart HTTP refuses `upload-archive`. UNVERIFIED by a
  live call in this pass; the shallow fetch does not depend on it.
- **A live read inside the leg.** It would make a bar leg depend on the network on every landing, and
  layer-expansions:465 reads the record offline.
- **Reading through `census.py`.** `tools/govkit/census.py` needs the adopter's working tree.
- **A per-row `channel` field for `deploy.currency`.** research-distribution-a's shape, rejected by
  §8 F2: `grant` is already the row's consent, and a second field is a second answer.
- **A `secret` field on a register row.** Rejected by DEPL-dShippedRelease-31 S1, whose `grant` is a
  scope; a derived reference needs no field.

## 5. Production-readiness checklist

- security — `measure` makes one anonymous read of a public advertisement and writes only under the
  git directory. `adopter_reading.py` reads under an emptied environment, a secret crossing only through
  the helper's pipe, for the row's own host over `https` and no other. `source_remote` is a value from a committed receipt, passed as one argv element, so
  a shell never sees it; a value starting `-` or naming a local path is `unverified`.
- perf / scale — one `ls-remote` per tick per adopter tree; one shallow fetch per register row per tick.
- error / empty / loading states — no receipt is an announced skip; no tag, a dead remote and an unknown
  `release` are `unverified`; an absent policy or runtime kit prints its line and runs on the default.
- observability — `measure` prints one line on every path; every path writes the record.
- risks — under `red` a fresh CI clone holds no record, so the leg reds until the job runs `measure`
  first, which `help/currency.md` states. A record is per clone, so two nodes measure separately, and
  nothing compares them.
- testing — the arms of §7, each a scratch repository with a bare remote and planted tags.
- migration — §4 "Migration".
- user docs — `help/currency.md`, and the lists of `help/runtime.md` and `help/loop.md`.

## 6. Acceptance criteria

- **AC1** — When `python check_currency.py --fixture --plant behind-3` runs over a scratch adopter whose
  receipt names the oldest of four release tags on a bare remote, it prints `behind 3` and the
  git directory holds the record named for HEAD with `verdict` `over`, and `git status --porcelain` in
  the scratch prints nothing.
  Red when: the count is off by one, the record lands in the tree, or no record is written.
- **AC2** — When `python check_currency.py --fixture --plant max-behind-<v>` runs for each of `0`, `1`,
  `2` and `4` over a committed `.governance/policy.toml` naming that `currency.max-behind`, an adopter
  one tag behind reads `over` under `0` and `within` under the rest, and one five behind reads `over`
  under all four; with no policy file the bound reads `2`.
  Red when: a value is ignored, or the default is not the catalogue's.
- **AC3** — When `--plant on-behind-note`, `on-behind-owner-item` and `on-behind-red` each run over an
  `over` record, the first prints one line and raises nothing, the second posts one stubbed
  `owner_items.py raise currency-behind` and a second run at the same newest tag posts none, and under
  the third `python check_currency.py --leg` exits 1 naming the count; under `note` the leg prints
  `currency — not armed` and exits 0.
  Red when: `red` reds with no record over the bound, or `owner-item` raises twice for one tag.
- **AC4** — When `python check_currency.py --fixture --plant dead-remote`, `no-tags` and `unknown-release`
  run, each record reads `unverified` with a named `reason`, `behind` `null`.
  Red when: any reads `level` or `within`, which is a dead probe or an empty population read as green.
- **AC5** — When `--plant source-mode` runs over a receipt with `install_from` `source`, it prints `source,
  0 behind`, makes no remote call (the plant's remote is unreachable) and `--leg` under `red` exits 0.
  Red when: a source receipt spawns `ls-remote`, or reads `unverified`.
- **AC6** — When `--plant any-commit` runs over a receipt with `install_from` `any-commit` and tags dated
  before and after the commit that last wrote the receipt, `behind` counts only the later tags.
  Red when: every tag counts, or the plant reads `unverified`.
- **AC7** — When `python check_currency.py --leg` runs under `red` with no record on the tree, it exits 1
  naming the dead probe; with the record on HEAD's parent only, it grades that record.
  Red when: an absent record passes, or the leg spawns `git ls-remote` (the plants `leg` and `source-mode` run
  under `GIT_TRACE` and read it: the local reads are in it and `ls-remote` is not. On Windows a process starts
  `git.exe` and never a script of that name on `PATH`, so a shim would log nothing and pass).
- **AC8** — When `python check_currency.py --fixture --plant watch-daily`, `watch-weekly` and
  `watch-every-session` run the real `cadence.py tick` over the shipped `kits-currency` row, its lease reads and
  writes held in one file, `measure` runs twice over
  two days under `daily`, once over two days of one ISO week under `weekly`, and twice in a day under
  `every-session`, once for each of two planted `GOV_SESSION_ID` values, the record's `watch` naming
  the value.
  Red when: `weekly` runs daily, or `every-session` reads as `daily`.
  fixture: the tick runs with `--now` and `GOV_TICK_HOST=session-start`, the policy file committed; the row's
  period and witness are TOOL-dWellOiledMachine-59 S8's and -13's. What a lease does is graded by the cadence
  program's own plants; these ran once over real leases on a bare remote in the build pass.
- **AC9** — When `--plant host-session-start`, `host-os-scheduler` and `host-cloud-routine` each commit that
  `kits.host` value and run `tick`, the record's `host` carries it; when `--plant host-registered` commits
  another registered host, the catalogue refuses the value by name, so the run says so and the record's `host`
  is the default, and with the policy reader stood in for the record carries the value; and when `python cadence.py tick --dry-run` runs under `host-cloud-routine` with no such host row, it
  prints `not ready` for `kits-currency` and runs nothing.
  Red when: a record carries another value than the policy reader answers, a refused value takes the default
  unsaid, or an unregistered host runs the row.
  fixture: `cadence.py` and `hosts.py` as TOOL-dWellOiledMachine-59 landed them and DEPL-dShippedRelease-3 S7
  and S8 leave them. The key's `registry` is words and no point tag, and S11 keeps its `allowed` as written.
- **AC10** — When `python adopter_reading.py --fixture --plant currency-<v>` runs for `pull-and-watch`,
  `push-branches` and `pull-only` over a register of four rows (one `over` with `branch-push`, one `over`
  with `read`, one whose remote is gone, one unregistered), the `pull-and-watch` run reports three and
  raises three `adopter-behind` items, the `push-branches` run offers only the first through a stub and
  never the dead one, and the `pull-only` run prints nothing and leaves four commits, one per row, under
  `refs/gov/adopters`, each with `route` `recorded`.
  Red when: a dead remote is offered, a `read` row is offered, or `pull-only` reports.
- **AC11** — When `python check_currency.py --fixture --plant shim-calls` runs with two lines in the git
  directory's `shim-calls.jsonl` and one `failed` row in the receipt's `steps`, the record's `shim_calls`
  is `2` and `steps_unapplied` is `1`; and when `python adopter_reading.py --fixture --plant reading` reads
  that adopter's remote, its record reads `shim_calls: unread` and a `steps-pending` figure.
  Red when: gov's record states a number it cannot have read.
- **AC12** — When `python tools/govkit/govkit.py update --target <a fixture> --to HEAD` runs against a
  scratch gov with a dead remote, it prints the `measurer: currency UNVERIFIED` line it prints today, naming the
  remote;
  and `grep -c "remote_probe_py" tools/lib/resolve-python.test.sh` prints `1`.
  Red when: the re-point changes a verdict word, or the copy has no parity row.
- **AC13** — When `python loop_lib.py --check` and `python cadence.py --check` run, both pass with
  `item.kits.currency`, `item.kits.adopters`, `kits-currency` and `kits-adopters` in their output, and
  `python record_kinds.py --check` names `record-kind.currency`.
  Red when: a route names no item, or the row's `host-key` has no catalogue row.
- **AC14** — When `python tools/policy/policy.py get deploy.currency` and the same for
  `currency.max-behind`, `currency.on-behind`, `kits.host` and `kits.watch-cadence` run, each prints its
  catalogue default, `grep -cE "^(deploy\.currency|currency\.|kits\.host|kits\.watch)"
  tools/policy/unsummarised-keys.txt` prints `0`, and `grep -n -E
  '"(deploy\.currency|currency\.(max|on)-behind|kits\.(host|watch-cadence))"' check_currency.py
  adopter_reading.py` prints a line for each of those keys, a literal argument or a module constant a call passes.
  Red when: a name stays listed, a key has no literal reader, or a row's `allowed` moved.
- **AC15** — When `grep -c kits.watch-cadence currency.md` runs from the `help` directory it prints at
  least `1`, and `help/README.md` links the page.
  Red when: the page is absent or a value is unstated.

## 7. Gates

`govkit selftest` · `govkit acceptance matrix` · `govkit refusal join` · `recall floor arms` · `measure-legs selftest` · `run-gates canary` · `run-gates gov canary` · `run-gates adopter e2e` · `python resolver (behaviour + inline parity + idiom ban)` · `policy check` · `policy fixtures` · `memory hygiene` · `recall floor` · `runtime session-binding fixtures` · `runtime workspace fixtures` · `commit-keys selftest` · `integrations release` · `kit/dogfood doc parity`

New arm: tools/run-gates/check_currency.py · covers AC1 AC2 AC3 AC4 AC5 AC6 AC7 AC8 AC11 · `--selftest` over every plant, its failing case the `no-tags` plant read `level` · none
New arm: tools/govkit/selftest.py · covers AC10 · `adopter_reading.py --fixture` under each `deploy.currency` value, its failing case a dead remote offered · none
New arm: tools/lib/resolve-python.test.sh · covers AC12 · the `remote_probe_py` row, its failing case a one-byte edit in `check_currency.py`'s copy · none

## 8. Open questions

- **F1 — Is the currency record committed?** layer-expansions:465 reads "the newest committed currency
  record", and a `session-start` run cannot land a commit in an adopter. Options: (a) a tracked
  `.governance/currency.json`, landed by whoever commits next; (b) a file under the git common
  directory; (c) a ref `refs/gov/currency/<sha>` through `write_gov_ref`. (a) dirties the tree on every
  probe, and `update`'s claimed-path checks and a lander's clean-tree rule then meet it. (c) needs the
  gov-ref block and a push from every adopter's session, which the run-gates kit does not carry. (b) is
  where this deployer already keeps state that must not dirty a tree (TOOL-dSafePassage-6 §8 F3) and
  costs a CI job one `measure` step. v2's clause names no home, so it is not a departure. RESOLVED
  (agent, 2026-10-30, delegated): (b), rung 3, the only option that runs on the default host. widens: none · relaxes: none
- **F2 — Is `deploy.currency` one value or per row?** Options: (a) one gov value; (b) a per-row
  `channel`; (c) one value, `push-branches` reaching only a row whose `grant` reads `branch-push`. Under
  (a) a preset setting `push-branches` would push to every adopter. (b) adds a field I6 does not spell.
  (c) makes the row's `grant` the adopter's consent, and DEPL-dShippedRelease-16 needs that scope anyway.
  RESOLVED (agent, 2026-10-30, delegated): (c), rung 3, most feature-rich with no new field. widens: none · relaxes: none
- **F3 — "Releases behind, per kit" (layer-expansions:458).** A product tag is one release, and which
  kit a release moved is in gov's history, which `ls-remote` does not return. Options in the adopter:
  (a) one figure with the receipt's `kits` listed; (b) fetch each tag into the adopter. (b) writes gov's
  objects into an adopter's repository on every probe, and `currency.max-behind` counts releases, not
  kits. RESOLVED (agent, 2026-10-30, delegated): (a) in `kits.currency`, rung 3, v2's clause not saying
  per kit; gov's `kits.adopters`, which holds the history, fills `behind` per kit, as
  DEPL-dShippedRelease-31 §4's field states. widens: none · relaxes: none
- **F4 — How `every-session` runs.** TOOL-dWellOiledMachine-59 S1 admits `daily` and `weekly`, and a
  cadence row's witness stops a second run that day (scout D fork 14, the brief's C10). Options: (a) ask
  for a `session` period kind and hold the value while it is unbuilt; (b) this build's own entry, the shape
  DEPL-dShippedRelease-3 S7 and S8 give `kits_cut.py session`: `tools/runtime/session-tick.sh` gains one
  line, `python check_currency.py session`, found through `resolve_kit_dir`, which reads `kits.host` and
  `kits.watch-cadence` and measures only when they read `session-start` and `every-session`; (c) a
  fragment of this unit's own, which wires a second hook for one line. (a) leaves a declared value dead
  at landing, against the clause's "each value seen". RESOLVED (agent, 2026-10-30, delegated): (b), rung
  3, with the extension offered back by the ask below. Revised 2026-12-04: the ask is withdrawn, since
  TOOL-dWellOiledMachine-13 S8 builds the kind `every-session` and -59 S8 admits it with the row field
  `period-key`, once for this build and dTendedCadence, in an ancestor that lands first. So the value is
  live at landing with no wait, and (a)'s defect is gone: S9's rows read `kits.watch-cadence` as their
  `period-key`, and (b)'s `session` line is not built. widens: none · relaxes: none
- **F5 — What `any-commit` counts from.** layer-expansions:458 says tags dated after the installed
  commit, and an adopter holds no gov object to date it. Options: (a) fetch `gov_commit` to date it; (b)
  the date of the adopter commit that last changed `.governance/install.json`;
  (c) a new receipt date field. (a) writes gov's objects here and (c) is DEPL-dShippedRelease-25's list,
  which holds none. (b) is at or after the installed commit, so it can undercount by the landing's lag
  and never overcounts. RESOLVED (agent, 2026-10-30, delegated): (b), rung 3.
  As built, (b) is the install's count alone, its date read in UTC. It reads `unverified` where the clone is
  shallow and that commit is its cut, since the oldest commit of a shallow clone seems to write every file and
  its date would hide releases and read `level`. Gov holds the history and needs no date: it counts the
  releases that the receipt's `gov_commit` does not hold, by ancestry. widens: none · relaxes: none
- **F6 — The ask this unit's rows need.** `item.kits.*` names no step, and `check_program` admits a
  route only to a declared item, `transition` or `stand-in`. RESOLVED (agent, 2026-10-30, delegated):
  a `kits` program and route target `end`, as TOOL-dLinkedLibrary-8 §8 F2 and F5 ask for `adopt`, rung
  3. Both asks are withdrawn. The first, ask row DEPL-dShippedRelease-38, is served in this build:
  DEPL-dShippedRelease-10 S13 adds `kits` to `tools/loop/loop_lib.py#PROGRAM_SEGMENTS`, so a
  step-less `item.kits.*` row names `step = "none"`, and admits TOOL-dLinkedLibrary-8 S13's route target
  `end`, `ROUTE_END`, on such a row; AC13 sees `check_program` pass `item.kits.currency`. The second,
  the session period of ask row DEPL-dShippedRelease-33, is TOOL-dWellOiledMachine-13 S8's
  `every-session` with -59 S8's `period-key`, which S9's rows read, and the `session` verb is not built
  (F4). widens: none · relaxes: none
- **F7 — Which slug do the program's owner items post under?** S4 named `kits-currency`, and
  `tools/unattended/unattended.sh#write_mail_post` refuses a build that is no build-folder name, so no item would
  post; S8 named none. Options: (a) `kitsCurrency` and `kitsAdopters`, letters alone, as
  DEPL-dShippedRelease-3 §8 F6 spells its own; (b) widen the shape test. (b) moves the guard every ref name built
  from a slug rests on. RESOLVED (agent, 2026-12-26, delegated): (a), rung 3. widens: none · relaxes: none
- **F8 — A route to an item no row declares yet.** `item.kits.offer` is DEPL-dShippedRelease-16's, built after
  this unit, and `check_program` refuses a route naming no declared item, so this unit's own pass would red.
  Options: (a) the stand-in form the table admits, naming the file that offers through a stub until then,
  re-pointed by unit 16; (b) declare `item.kits.offer` here. (b) gives one item two owners. RESOLVED (agent,
  2026-12-26, delegated): (a), rung 3, the form landed for a route that reaches a later build. widens: none ·
  relaxes: none

## 9. Revision log

- rev-1 · 2026-10-30 · initial draft, from the packet's Items 7, layer-expansions:458-467, :470-477,
  scout D's unit 7 row, its disagreements 4, 10, 11 and 14, its forks 2, 3, 11 and 14, and the brief's
  C10 and I6, I15, I16.
- rev-2 · 2026-10-30 · §3 · the Edges gain the mirror of each edge the round-1 spec audit's promoted units declare toward this unit (units 78); no scope, design or criterion moved.
- rev-3 · 2026-12-04 · §2 S9 · §3 Non-goals, Edges · §4 Data model, The cadence, The items, Inventory, Files touched · §6 AC8 · §8 F4, F6 · both asks of F6 are withdrawn: the rows sit in DEPL-dShippedRelease-10 S13's `kits` segment at `step = "none"` and route to TOOL-dLinkedLibrary-8 S13's `end`, and S9's rows take `period-key = "kits.watch-cadence"` over TOOL-dWellOiledMachine-13 S8's `every-session` and -59 S8's field, the `session` verb and its hook line no longer built and the record gaining `watch`, by the brief 2026-12-04-prompt-DEPL-dShippedRelease-3-askfold-brief and the record 2026-12-04-build-DEPL-dShippedRelease-1-askfold, rows 6, 7.
- rev-4 · 2026-12-26 · §2 preconditions, S1, S3 to S6 and S8 to S11, §3, §4, §6 AC8, AC9, AC12 and AC14, §7, §8 F7 and F8, §10 · re-grounded on HEAD `04fefcde5c`: the parents read as landed, the mailbox refuses a slug with a hyphen (F7), the run-gates kit holds a policy read of its own, the shim journal sits in the working tree's git directory, a cadence row carries `kit`, `anchor` and an argv of tokens, the ref writer needs a door, a command row's verb is one segment, `routes` is inline and the offer route stands in until unit 16 (F8), the documented keys leave the docs ledger, the leg line gains the legs `tools/runtime/owner_items.py` trips, and line citations and the retired reuse lookup give way to names and the scout's record, by the brief 2026-12-26-prompt-DEPL-dShippedRelease-1-reground-brief.
- rev-5 · 2026-12-27 · §7 · the leg line gains `integrations release`, whose guards Files touched trips since DEPL-dShippedRelease-15's kit, as the spec-token checker named it at 25a6a4b691, by the brief 2026-12-27-prompt-DEPL-dShippedRelease-94-spec-legs-brief; nothing else moved.
- rev-6 · 2026-12-29 · §2 S1, S2, S4, S5, S7 and S8, §3 Edges, §4 Data model, The verdicts, The remote read, The route, The items, Inventory, Migration, Rollout and Files touched, §5 security and user docs, §6 AC7, AC8 and AC9, §7, §8 F5 · the built unit's deviation records folded, each checked against the pass commit `50c65c6344`: 2026-12-29-build-DEPL-dShippedRelease-7-deviation-1112 (the block's row is an `[[inline]]` table of `tools/lib/kit.toml`, and the engine carries the bounded runner; Files touched follows), 2026-12-29-build-DEPL-dShippedRelease-7-deviation-1113 (a receipt in source mode below schema 5 reads `source`; The verdicts and Migration follow), 2026-12-29-build-DEPL-dShippedRelease-7-deviation-1114 (the install's day is read in UTC, a shallow clone's cut reads `unverified`, and gov counts by ancestry; S2, S7 and The verdicts follow), 2026-12-29-build-DEPL-dShippedRelease-7-deviation-1115 (the route is a pure answer, `write_behind_item` raises, and a failed raise exits 1), 2026-12-29-build-DEPL-dShippedRelease-7-deviation-1116 (gov's row of the leg runs `--selftest`, an unread `currency.on-behind` reds, and the bound is the one that stands now; Inventory follows), 2026-12-29-build-DEPL-dShippedRelease-7-deviation-1117 (the helper answers for the row's host over `https` alone and sits on every such row; §5 follows), 2026-12-29-build-DEPL-dShippedRelease-7-deviation-1118 (gov's tags are its remote's, and `behind` goes through `derive_kit_deltas`; Edges follows), 2026-12-29-build-DEPL-dShippedRelease-7-deviation-1119 (a commit is written where the reading changed, an offer is looked for on the whole ref, and an absent offer program is recorded in `why`; Data model, The route and The items follow), 2026-12-29-build-DEPL-dShippedRelease-7-deviation-1120 (git's own trace says that no remote was asked), 2026-12-29-build-DEPL-dShippedRelease-7-deviation-1121 (the lease store of the watch plants is one file), 2026-12-29-build-DEPL-dShippedRelease-7-deviation-1122 (the policy reader refuses another registered host today, so that plant stands in for it), 2026-12-29-build-DEPL-dShippedRelease-7-deviation-1123 (the further homes of the leg, the record kind and the commands; §5 follows, and the leg line of §7 gains the leg that `memory/HYGIENE.md` trips); no status, no criterion's label and no other criterion moved, by the brief 2026-12-29-prompt-DEPL-dShippedRelease-7-fold.

## 10. Reuse audit

The seams extended are `tools/govkit/govkit.py#resolve_measurer_currency` for the probe, whose
read moves into `tools/lib/` as the second instance, on the `remote_ladder_py` pattern;
`tools/run-gates/check-receipt.py` as the sibling that needs no gov checkout, with its leg in
`tools/run-gates/kit.toml`; `tools/run-gates/verdict_backends.py#read_policy_value`; `tools/govkit/adopters.toml` through `read_adopter_rows`; and
`point.cadence-items` for the schedule. The scout's record, `2026-10-30-build-DEPL-dShippedRelease-7-reuse-scout-d.md`, names
no currency code, and none has landed at `04fefcde5c`, so for the count and the register reading
no existing seam fits; the seams above come from reading source.
Its disagreement 4 is S6; disagreement 10 and 11 are §8 F4 and the consumes-from on
DEPL-dShippedRelease-3. Recall surfaced `gap-deploy-04`'s own records and the skeptic's C5-F1, which
DEPL-dShippedRelease-25 closes.

Recall terms used: `python tools/memory-recall/query.py "how is adopter currency measured, which adopter is behind and who reports it" --terms "adopter currency receipt releases behind ls-remote kits.currency adopters.toml register pull-and-watch unverified"`
