# DEPL-dShippedRelease-15 — promotion through environments: the `integrations` kit, the seven `release.*` items and a compare-and-swap on every promote

**Status:** CLOSED · rev-9 · 2026-12-27 · node d · Tier-2 · base 04fefcde · streams deployer · order 12 · advances DEPL-dShippedRelease-32

**Carries:** cl-dClosedLoop-0425@3b7313d6 whole
**Carries:** node:item.release.pick
**Carries:** node:item.release.approve-auto
**Carries:** node:item.release.approve-owner
**Carries:** node:item.release.promote
**Carries:** node:item.release.verify
**Carries:** node:item.release.route
**Carries:** node:item.release.record
**Carries:** node:record-kind.release
**Carries:** node:record-kind.release-exit
**Carries:** node:policy-key.deploy.runs
**Carries:** node:policy-key.deploy.promotion
**Carries:** node:policy-key.deploy.on-verify-fail
**Carries:** node:policy-key.release.environments

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-10-30-build-DEPL-dShippedRelease-1-agent-ledger.md](../build/2026-10-30-build-DEPL-dShippedRelease-1-agent-ledger.md) | log | DEPL-dShippedRelease-1 DEPL-dShippedRelease-2 DEPL-dShippedRelease-3 DEPL-dShippedRelease-4 DEPL-dShippedRelease-5 DEPL-dShippedRelease-6 DEPL-dShippedRelease-7 DEPL-dShippedRelease-8 DEPL-dShippedRelease-9 DEPL-dShippedRelease-10 DEPL-dShippedRelease-11 DEPL-dShippedRelease-12 DEPL-dShippedRelease-13 DEPL-dShippedRelease-14 DEPL-dShippedRelease-16 DEPL-dShippedRelease-17 DEPL-dShippedRelease-18 DEPL-dShippedRelease-19 DEPL-dShippedRelease-20 DEPL-dShippedRelease-21 DEPL-dShippedRelease-22 DEPL-dShippedRelease-23 DEPL-dShippedRelease-24 DEPL-dShippedRelease-25 DEPL-dShippedRelease-26 DEPL-dShippedRelease-27 DEPL-dShippedRelease-28 DEPL-dShippedRelease-29 DEPL-dShippedRelease-30 DEPL-dShippedRelease-31 DEPL-dShippedRelease-49 DEPL-dShippedRelease-50 DEPL-dShippedRelease-51 DEPL-dShippedRelease-52 DEPL-dShippedRelease-53 DEPL-dShippedRelease-54 DEPL-dShippedRelease-55 DEPL-dShippedRelease-56 DEPL-dShippedRelease-57 DEPL-dShippedRelease-58 DEPL-dShippedRelease-59 DEPL-dShippedRelease-60 DEPL-dShippedRelease-61 DEPL-dShippedRelease-62 DEPL-dShippedRelease-63 DEPL-dShippedRelease-64 DEPL-dShippedRelease-65 DEPL-dShippedRelease-66 DEPL-dShippedRelease-67 DEPL-dShippedRelease-68 DEPL-dShippedRelease-69 DEPL-dShippedRelease-70 DEPL-dShippedRelease-71 DEPL-dShippedRelease-72 DEPL-dShippedRelease-73 DEPL-dShippedRelease-74 DEPL-dShippedRelease-75 DEPL-dShippedRelease-76 DEPL-dShippedRelease-77 DEPL-dShippedRelease-78 DEPL-dShippedRelease-79 DEPL-dShippedRelease-80 DEPL-dShippedRelease-81 DEPL-dShippedRelease-82 DEPL-dShippedRelease-83 DEPL-dShippedRelease-84 DEPL-dShippedRelease-85 DEPL-dShippedRelease-86 DEPL-dShippedRelease-87 DEPL-dShippedRelease-88 DEPL-dShippedRelease-89 DEPL-dShippedRelease-90 DEPL-dShippedRelease-91 DEPL-dShippedRelease-92 DEPL-dShippedRelease-93 DEPL-dShippedRelease-94 DEPL-dShippedRelease-95 DEPL-dShippedRelease-96 DEPL-dShippedRelease-97 DEPL-dShippedRelease-98 DEPL-dShippedRelease-99 DEPL-dShippedRelease-100 DEPL-dShippedRelease-101 DEPL-dShippedRelease-102 DEPL-dShippedRelease-103 DEPL-dShippedRelease-104 DEPL-dShippedRelease-105 DEPL-dShippedRelease-106 DEPL-dShippedRelease-108 DEPL-dShippedRelease-109 DEPL-dShippedRelease-110 DEPL-dShippedRelease-111 DEPL-dShippedRelease-112 DEPL-dShippedRelease-113 DEPL-dShippedRelease-114 DEPL-dShippedRelease-115 DEPL-dShippedRelease-116 DEPL-dShippedRelease-117 DEPL-dShippedRelease-118 DEPL-dShippedRelease-119 DEPL-dShippedRelease-120 DEPL-dShippedRelease-121 DEPL-dShippedRelease-122 DEPL-dShippedRelease-123 DEPL-dShippedRelease-124 DEPL-dShippedRelease-125 DEPL-dShippedRelease-126 DEPL-dShippedRelease-127 DEPL-dShippedRelease-128 DEPL-dShippedRelease-129 DEPL-dShippedRelease-130 DEPL-dShippedRelease-131 DEPL-dShippedRelease-132 DEPL-dShippedRelease-133 DEPL-dShippedRelease-134 DEPL-dShippedRelease-135 DEPL-dShippedRelease-136 DEPL-dShippedRelease-137 DEPL-dShippedRelease-138 DEPL-dShippedRelease-140 DEPL-dShippedRelease-141 DEPL-dShippedRelease-142 DEPL-dShippedRelease-143 DEPL-dShippedRelease-144 DEPL-dShippedRelease-145 DEPL-dShippedRelease-178 DEPL-dShippedRelease-179 |
| [2026-10-30-build-DEPL-dShippedRelease-1-spec-stage-returns.md](../build/2026-10-30-build-DEPL-dShippedRelease-1-spec-stage-returns.md) | research | DEPL-dShippedRelease-1 DEPL-dShippedRelease-2 DEPL-dShippedRelease-3 DEPL-dShippedRelease-4 DEPL-dShippedRelease-5 DEPL-dShippedRelease-6 DEPL-dShippedRelease-7 DEPL-dShippedRelease-8 DEPL-dShippedRelease-9 DEPL-dShippedRelease-10 DEPL-dShippedRelease-11 DEPL-dShippedRelease-12 DEPL-dShippedRelease-13 DEPL-dShippedRelease-14 DEPL-dShippedRelease-16 DEPL-dShippedRelease-17 DEPL-dShippedRelease-18 DEPL-dShippedRelease-19 DEPL-dShippedRelease-20 DEPL-dShippedRelease-21 DEPL-dShippedRelease-22 DEPL-dShippedRelease-23 DEPL-dShippedRelease-24 DEPL-dShippedRelease-25 DEPL-dShippedRelease-26 DEPL-dShippedRelease-27 DEPL-dShippedRelease-28 DEPL-dShippedRelease-29 DEPL-dShippedRelease-30 DEPL-dShippedRelease-31 |
| [2026-10-30-build-DEPL-dShippedRelease-3-reuse-scout-c.md](../build/2026-10-30-build-DEPL-dShippedRelease-3-reuse-scout-c.md) | research | DEPL-dShippedRelease-3 DEPL-dShippedRelease-6 DEPL-dShippedRelease-8 DEPL-dShippedRelease-19 DEPL-dShippedRelease-22 DEPL-dShippedRelease-26 |
| [2026-12-26-build-DEPL-dShippedRelease-1-role-metrics.tsv](../build/2026-12-26-build-DEPL-dShippedRelease-1-role-metrics.tsv) | log | DEPL-dShippedRelease-1 DEPL-dShippedRelease-2 DEPL-dShippedRelease-3 DEPL-dShippedRelease-4 DEPL-dShippedRelease-5 DEPL-dShippedRelease-6 DEPL-dShippedRelease-7 DEPL-dShippedRelease-8 DEPL-dShippedRelease-9 DEPL-dShippedRelease-10 DEPL-dShippedRelease-11 DEPL-dShippedRelease-12 DEPL-dShippedRelease-13 DEPL-dShippedRelease-14 DEPL-dShippedRelease-16 DEPL-dShippedRelease-17 DEPL-dShippedRelease-18 DEPL-dShippedRelease-19 DEPL-dShippedRelease-20 DEPL-dShippedRelease-21 DEPL-dShippedRelease-22 DEPL-dShippedRelease-23 DEPL-dShippedRelease-24 DEPL-dShippedRelease-25 DEPL-dShippedRelease-26 DEPL-dShippedRelease-27 DEPL-dShippedRelease-28 DEPL-dShippedRelease-29 DEPL-dShippedRelease-30 DEPL-dShippedRelease-31 DEPL-dShippedRelease-49 DEPL-dShippedRelease-50 DEPL-dShippedRelease-51 DEPL-dShippedRelease-52 DEPL-dShippedRelease-53 DEPL-dShippedRelease-54 DEPL-dShippedRelease-55 DEPL-dShippedRelease-56 DEPL-dShippedRelease-57 DEPL-dShippedRelease-58 DEPL-dShippedRelease-59 DEPL-dShippedRelease-60 DEPL-dShippedRelease-61 DEPL-dShippedRelease-62 DEPL-dShippedRelease-63 DEPL-dShippedRelease-64 DEPL-dShippedRelease-65 DEPL-dShippedRelease-66 DEPL-dShippedRelease-67 DEPL-dShippedRelease-68 DEPL-dShippedRelease-69 DEPL-dShippedRelease-70 DEPL-dShippedRelease-71 DEPL-dShippedRelease-72 DEPL-dShippedRelease-73 DEPL-dShippedRelease-74 DEPL-dShippedRelease-75 DEPL-dShippedRelease-76 DEPL-dShippedRelease-77 DEPL-dShippedRelease-78 DEPL-dShippedRelease-79 DEPL-dShippedRelease-80 DEPL-dShippedRelease-81 DEPL-dShippedRelease-82 DEPL-dShippedRelease-83 DEPL-dShippedRelease-84 DEPL-dShippedRelease-85 DEPL-dShippedRelease-86 DEPL-dShippedRelease-87 DEPL-dShippedRelease-88 DEPL-dShippedRelease-89 DEPL-dShippedRelease-90 DEPL-dShippedRelease-91 DEPL-dShippedRelease-92 DEPL-dShippedRelease-93 DEPL-dShippedRelease-94 DEPL-dShippedRelease-95 DEPL-dShippedRelease-96 DEPL-dShippedRelease-97 DEPL-dShippedRelease-98 DEPL-dShippedRelease-99 DEPL-dShippedRelease-100 DEPL-dShippedRelease-101 DEPL-dShippedRelease-102 DEPL-dShippedRelease-103 DEPL-dShippedRelease-104 DEPL-dShippedRelease-105 DEPL-dShippedRelease-106 DEPL-dShippedRelease-108 DEPL-dShippedRelease-109 DEPL-dShippedRelease-110 DEPL-dShippedRelease-111 DEPL-dShippedRelease-112 DEPL-dShippedRelease-113 DEPL-dShippedRelease-114 DEPL-dShippedRelease-115 DEPL-dShippedRelease-116 DEPL-dShippedRelease-117 DEPL-dShippedRelease-118 DEPL-dShippedRelease-119 DEPL-dShippedRelease-120 DEPL-dShippedRelease-121 DEPL-dShippedRelease-122 DEPL-dShippedRelease-123 DEPL-dShippedRelease-124 DEPL-dShippedRelease-125 DEPL-dShippedRelease-126 DEPL-dShippedRelease-127 DEPL-dShippedRelease-128 DEPL-dShippedRelease-129 DEPL-dShippedRelease-130 DEPL-dShippedRelease-131 DEPL-dShippedRelease-132 DEPL-dShippedRelease-133 DEPL-dShippedRelease-134 DEPL-dShippedRelease-135 DEPL-dShippedRelease-136 DEPL-dShippedRelease-137 DEPL-dShippedRelease-138 DEPL-dShippedRelease-140 DEPL-dShippedRelease-141 DEPL-dShippedRelease-142 DEPL-dShippedRelease-143 DEPL-dShippedRelease-144 DEPL-dShippedRelease-145 DEPL-dShippedRelease-178 DEPL-dShippedRelease-179 |
| [2026-12-27-build-DEPL-dShippedRelease-15-1-acceptance-ledger.md](../build/2026-12-27-build-DEPL-dShippedRelease-15-1-acceptance-ledger.md) | log | — |
| [2026-12-27-build-DEPL-dShippedRelease-15-deviation-920.md](../build/2026-12-27-build-DEPL-dShippedRelease-15-deviation-920.md) | deviation | — |
| [2026-12-27-build-DEPL-dShippedRelease-15-deviation-921.md](../build/2026-12-27-build-DEPL-dShippedRelease-15-deviation-921.md) | deviation | — |
| [2026-12-27-build-DEPL-dShippedRelease-15-deviation-922.md](../build/2026-12-27-build-DEPL-dShippedRelease-15-deviation-922.md) | deviation | — |
| [2026-12-27-build-DEPL-dShippedRelease-15-deviation-923.md](../build/2026-12-27-build-DEPL-dShippedRelease-15-deviation-923.md) | deviation | — |
| [2026-12-27-build-DEPL-dShippedRelease-15-deviation-924.md](../build/2026-12-27-build-DEPL-dShippedRelease-15-deviation-924.md) | deviation | — |
| [2026-12-27-build-DEPL-dShippedRelease-15-deviation-925.md](../build/2026-12-27-build-DEPL-dShippedRelease-15-deviation-925.md) | deviation | — |
| [2026-12-27-build-DEPL-dShippedRelease-15-deviation-926.md](../build/2026-12-27-build-DEPL-dShippedRelease-15-deviation-926.md) | deviation | — |
| [2026-12-27-build-DEPL-dShippedRelease-15-deviation-927.md](../build/2026-12-27-build-DEPL-dShippedRelease-15-deviation-927.md) | deviation | — |
| [2026-12-27-build-DEPL-dShippedRelease-15-deviation-928.md](../build/2026-12-27-build-DEPL-dShippedRelease-15-deviation-928.md) | deviation | — |
| [2026-12-27-build-DEPL-dShippedRelease-15-widen-31.md](../build/2026-12-27-build-DEPL-dShippedRelease-15-widen-31.md) | widen | — |
| [2026-12-30-build-DEPL-dShippedRelease-1-seen-red.md](../build/2026-12-30-build-DEPL-dShippedRelease-1-seen-red.md) | journal | DEPL-dShippedRelease-1 DEPL-dShippedRelease-3 DEPL-dShippedRelease-4 DEPL-dShippedRelease-6 DEPL-dShippedRelease-7 DEPL-dShippedRelease-8 DEPL-dShippedRelease-9 DEPL-dShippedRelease-10 DEPL-dShippedRelease-11 DEPL-dShippedRelease-16 DEPL-dShippedRelease-17 DEPL-dShippedRelease-19 DEPL-dShippedRelease-20 DEPL-dShippedRelease-21 DEPL-dShippedRelease-22 DEPL-dShippedRelease-23 DEPL-dShippedRelease-24 DEPL-dShippedRelease-26 DEPL-dShippedRelease-27 DEPL-dShippedRelease-31 DEPL-dShippedRelease-66 DEPL-dShippedRelease-69 DEPL-dShippedRelease-102 DEPL-dShippedRelease-122 DEPL-dShippedRelease-125 DEPL-dShippedRelease-126 DEPL-dShippedRelease-128 DEPL-dShippedRelease-143 DEPL-dShippedRelease-179 |
| [2026-10-30-prompt-DEPL-dShippedRelease-1-spec-brief.md](../prompts/2026-10-30-prompt-DEPL-dShippedRelease-1-spec-brief.md) | research | DEPL-dShippedRelease-1 DEPL-dShippedRelease-2 DEPL-dShippedRelease-3 DEPL-dShippedRelease-4 DEPL-dShippedRelease-5 DEPL-dShippedRelease-6 DEPL-dShippedRelease-7 DEPL-dShippedRelease-8 DEPL-dShippedRelease-9 DEPL-dShippedRelease-10 DEPL-dShippedRelease-11 DEPL-dShippedRelease-12 DEPL-dShippedRelease-13 DEPL-dShippedRelease-14 DEPL-dShippedRelease-16 DEPL-dShippedRelease-17 DEPL-dShippedRelease-18 DEPL-dShippedRelease-19 DEPL-dShippedRelease-20 DEPL-dShippedRelease-21 DEPL-dShippedRelease-22 DEPL-dShippedRelease-23 DEPL-dShippedRelease-24 DEPL-dShippedRelease-25 DEPL-dShippedRelease-26 DEPL-dShippedRelease-27 DEPL-dShippedRelease-28 DEPL-dShippedRelease-29 DEPL-dShippedRelease-30 DEPL-dShippedRelease-31 |
| [2026-11-03-prompt-DEPL-dShippedRelease-1-parents-crosscheck.md](../prompts/2026-11-03-prompt-DEPL-dShippedRelease-1-parents-crosscheck.md) | research | DEPL-dShippedRelease-1 DEPL-dShippedRelease-4 DEPL-dShippedRelease-5 DEPL-dShippedRelease-6 DEPL-dShippedRelease-11 DEPL-dShippedRelease-12 DEPL-dShippedRelease-30 DEPL-dShippedRelease-58 DEPL-dShippedRelease-68 DEPL-dShippedRelease-69 DEPL-dShippedRelease-78 DEPL-dShippedRelease-94 DEPL-dShippedRelease-95 DEPL-dShippedRelease-123 DEPL-dShippedRelease-125 DEPL-dShippedRelease-129 DEPL-dShippedRelease-138 DEPL-dShippedRelease-144 |
| [2026-12-27-prompt-DEPL-dShippedRelease-15-1-prompt-writer.md](../prompts/2026-12-27-prompt-DEPL-dShippedRelease-15-1-prompt-writer.md) | log | — |
| [2026-12-27-prompt-DEPL-dShippedRelease-15-2-spec-writer.md](../prompts/2026-12-27-prompt-DEPL-dShippedRelease-15-2-spec-writer.md) | log | — |
| [2026-12-27-prompt-DEPL-dShippedRelease-15-build-brief.md](../prompts/2026-12-27-prompt-DEPL-dShippedRelease-15-build-brief.md) | research | — |
| [2026-12-27-prompt-DEPL-dShippedRelease-15-fold.md](../prompts/2026-12-27-prompt-DEPL-dShippedRelease-15-fold.md) | research | — |
| [2026-10-30-review-DEPL-dShippedRelease-1-spec-audit-round1.md](../reviews/2026-10-30-review-DEPL-dShippedRelease-1-spec-audit-round1.md) | spec-audit | DEPL-dShippedRelease-10 DEPL-dShippedRelease-21 DEPL-dShippedRelease-23 DEPL-dShippedRelease-31 DEPL-dShippedRelease-11 DEPL-dShippedRelease-12 DEPL-dShippedRelease-1 DEPL-dShippedRelease-2 DEPL-dShippedRelease-13 DEPL-dShippedRelease-4 DEPL-dShippedRelease-14 DEPL-dShippedRelease-6 DEPL-dShippedRelease-27 DEPL-dShippedRelease-5 DEPL-dShippedRelease-30 DEPL-dShippedRelease-3 DEPL-dShippedRelease-25 DEPL-dShippedRelease-7 DEPL-dShippedRelease-16 DEPL-dShippedRelease-20 DEPL-dShippedRelease-17 DEPL-dShippedRelease-28 DEPL-dShippedRelease-29 DEPL-dShippedRelease-18 DEPL-dShippedRelease-24 DEPL-dShippedRelease-8 DEPL-dShippedRelease-26 DEPL-dShippedRelease-19 DEPL-dShippedRelease-22 DEPL-dShippedRelease-9 |
| [2026-12-30-review-DEPL-dShippedRelease-1-closing-diff-review-area-a-round1.md](../reviews/2026-12-30-review-DEPL-dShippedRelease-1-closing-diff-review-area-a-round1.md) | diff-review | DEPL-dShippedRelease-1 DEPL-dShippedRelease-2 DEPL-dShippedRelease-3 DEPL-dShippedRelease-4 DEPL-dShippedRelease-5 DEPL-dShippedRelease-6 DEPL-dShippedRelease-7 DEPL-dShippedRelease-8 DEPL-dShippedRelease-9 DEPL-dShippedRelease-10 DEPL-dShippedRelease-11 DEPL-dShippedRelease-12 DEPL-dShippedRelease-13 DEPL-dShippedRelease-14 DEPL-dShippedRelease-16 DEPL-dShippedRelease-17 DEPL-dShippedRelease-18 DEPL-dShippedRelease-19 DEPL-dShippedRelease-20 DEPL-dShippedRelease-21 DEPL-dShippedRelease-22 DEPL-dShippedRelease-23 DEPL-dShippedRelease-24 DEPL-dShippedRelease-25 DEPL-dShippedRelease-26 DEPL-dShippedRelease-27 DEPL-dShippedRelease-28 DEPL-dShippedRelease-29 DEPL-dShippedRelease-30 DEPL-dShippedRelease-31 DEPL-dShippedRelease-49 DEPL-dShippedRelease-50 DEPL-dShippedRelease-51 DEPL-dShippedRelease-52 DEPL-dShippedRelease-53 DEPL-dShippedRelease-54 DEPL-dShippedRelease-55 DEPL-dShippedRelease-56 DEPL-dShippedRelease-57 DEPL-dShippedRelease-58 DEPL-dShippedRelease-59 DEPL-dShippedRelease-60 DEPL-dShippedRelease-61 DEPL-dShippedRelease-62 DEPL-dShippedRelease-63 DEPL-dShippedRelease-64 DEPL-dShippedRelease-65 DEPL-dShippedRelease-66 DEPL-dShippedRelease-67 DEPL-dShippedRelease-68 DEPL-dShippedRelease-69 DEPL-dShippedRelease-70 DEPL-dShippedRelease-71 DEPL-dShippedRelease-72 DEPL-dShippedRelease-73 DEPL-dShippedRelease-74 DEPL-dShippedRelease-75 DEPL-dShippedRelease-76 DEPL-dShippedRelease-77 DEPL-dShippedRelease-78 DEPL-dShippedRelease-79 DEPL-dShippedRelease-80 DEPL-dShippedRelease-81 DEPL-dShippedRelease-82 DEPL-dShippedRelease-83 DEPL-dShippedRelease-84 DEPL-dShippedRelease-85 DEPL-dShippedRelease-86 DEPL-dShippedRelease-87 DEPL-dShippedRelease-88 DEPL-dShippedRelease-89 DEPL-dShippedRelease-90 DEPL-dShippedRelease-91 DEPL-dShippedRelease-92 DEPL-dShippedRelease-93 DEPL-dShippedRelease-94 DEPL-dShippedRelease-95 DEPL-dShippedRelease-96 DEPL-dShippedRelease-97 DEPL-dShippedRelease-98 DEPL-dShippedRelease-99 DEPL-dShippedRelease-100 DEPL-dShippedRelease-101 DEPL-dShippedRelease-102 DEPL-dShippedRelease-103 DEPL-dShippedRelease-104 DEPL-dShippedRelease-105 DEPL-dShippedRelease-106 DEPL-dShippedRelease-108 DEPL-dShippedRelease-109 DEPL-dShippedRelease-110 DEPL-dShippedRelease-111 DEPL-dShippedRelease-112 DEPL-dShippedRelease-113 DEPL-dShippedRelease-114 DEPL-dShippedRelease-115 DEPL-dShippedRelease-116 DEPL-dShippedRelease-117 DEPL-dShippedRelease-118 DEPL-dShippedRelease-119 DEPL-dShippedRelease-120 DEPL-dShippedRelease-121 DEPL-dShippedRelease-122 DEPL-dShippedRelease-123 DEPL-dShippedRelease-124 DEPL-dShippedRelease-125 DEPL-dShippedRelease-126 DEPL-dShippedRelease-127 DEPL-dShippedRelease-128 DEPL-dShippedRelease-129 DEPL-dShippedRelease-130 DEPL-dShippedRelease-131 DEPL-dShippedRelease-132 DEPL-dShippedRelease-133 DEPL-dShippedRelease-134 DEPL-dShippedRelease-135 DEPL-dShippedRelease-136 DEPL-dShippedRelease-137 DEPL-dShippedRelease-138 DEPL-dShippedRelease-140 DEPL-dShippedRelease-141 DEPL-dShippedRelease-142 DEPL-dShippedRelease-143 DEPL-dShippedRelease-144 DEPL-dShippedRelease-145 |
| [2026-12-30-review-DEPL-dShippedRelease-1-closing-diff-review-area-b-round1.md](../reviews/2026-12-30-review-DEPL-dShippedRelease-1-closing-diff-review-area-b-round1.md) | diff-review | DEPL-dShippedRelease-1 DEPL-dShippedRelease-2 DEPL-dShippedRelease-3 DEPL-dShippedRelease-4 DEPL-dShippedRelease-5 DEPL-dShippedRelease-6 DEPL-dShippedRelease-7 DEPL-dShippedRelease-8 DEPL-dShippedRelease-9 DEPL-dShippedRelease-10 DEPL-dShippedRelease-11 DEPL-dShippedRelease-12 DEPL-dShippedRelease-13 DEPL-dShippedRelease-14 DEPL-dShippedRelease-16 DEPL-dShippedRelease-17 DEPL-dShippedRelease-18 DEPL-dShippedRelease-19 DEPL-dShippedRelease-20 DEPL-dShippedRelease-21 DEPL-dShippedRelease-22 DEPL-dShippedRelease-23 DEPL-dShippedRelease-24 DEPL-dShippedRelease-25 DEPL-dShippedRelease-26 DEPL-dShippedRelease-27 DEPL-dShippedRelease-28 DEPL-dShippedRelease-29 DEPL-dShippedRelease-30 DEPL-dShippedRelease-31 DEPL-dShippedRelease-49 DEPL-dShippedRelease-50 DEPL-dShippedRelease-51 DEPL-dShippedRelease-52 DEPL-dShippedRelease-53 DEPL-dShippedRelease-54 DEPL-dShippedRelease-55 DEPL-dShippedRelease-56 DEPL-dShippedRelease-57 DEPL-dShippedRelease-58 DEPL-dShippedRelease-59 DEPL-dShippedRelease-60 DEPL-dShippedRelease-61 DEPL-dShippedRelease-62 DEPL-dShippedRelease-63 DEPL-dShippedRelease-64 DEPL-dShippedRelease-65 DEPL-dShippedRelease-66 DEPL-dShippedRelease-67 DEPL-dShippedRelease-68 DEPL-dShippedRelease-69 DEPL-dShippedRelease-70 DEPL-dShippedRelease-71 DEPL-dShippedRelease-72 DEPL-dShippedRelease-73 DEPL-dShippedRelease-74 DEPL-dShippedRelease-75 DEPL-dShippedRelease-76 DEPL-dShippedRelease-77 DEPL-dShippedRelease-78 DEPL-dShippedRelease-79 DEPL-dShippedRelease-80 DEPL-dShippedRelease-81 DEPL-dShippedRelease-82 DEPL-dShippedRelease-83 DEPL-dShippedRelease-84 DEPL-dShippedRelease-85 DEPL-dShippedRelease-86 DEPL-dShippedRelease-87 DEPL-dShippedRelease-88 DEPL-dShippedRelease-89 DEPL-dShippedRelease-90 DEPL-dShippedRelease-91 DEPL-dShippedRelease-92 DEPL-dShippedRelease-93 DEPL-dShippedRelease-94 DEPL-dShippedRelease-95 DEPL-dShippedRelease-96 DEPL-dShippedRelease-97 DEPL-dShippedRelease-98 DEPL-dShippedRelease-99 DEPL-dShippedRelease-100 DEPL-dShippedRelease-101 DEPL-dShippedRelease-102 DEPL-dShippedRelease-103 DEPL-dShippedRelease-104 DEPL-dShippedRelease-105 DEPL-dShippedRelease-106 DEPL-dShippedRelease-108 DEPL-dShippedRelease-109 DEPL-dShippedRelease-110 DEPL-dShippedRelease-111 DEPL-dShippedRelease-112 DEPL-dShippedRelease-113 DEPL-dShippedRelease-114 DEPL-dShippedRelease-115 DEPL-dShippedRelease-116 DEPL-dShippedRelease-117 DEPL-dShippedRelease-118 DEPL-dShippedRelease-119 DEPL-dShippedRelease-120 DEPL-dShippedRelease-121 DEPL-dShippedRelease-122 DEPL-dShippedRelease-123 DEPL-dShippedRelease-124 DEPL-dShippedRelease-125 DEPL-dShippedRelease-126 DEPL-dShippedRelease-127 DEPL-dShippedRelease-128 DEPL-dShippedRelease-129 DEPL-dShippedRelease-130 DEPL-dShippedRelease-131 DEPL-dShippedRelease-132 DEPL-dShippedRelease-133 DEPL-dShippedRelease-134 DEPL-dShippedRelease-135 DEPL-dShippedRelease-136 DEPL-dShippedRelease-137 DEPL-dShippedRelease-138 DEPL-dShippedRelease-140 DEPL-dShippedRelease-141 DEPL-dShippedRelease-142 DEPL-dShippedRelease-143 DEPL-dShippedRelease-144 DEPL-dShippedRelease-145 |
| [2026-12-30-review-DEPL-dShippedRelease-1-closing-diff-review-area-c-round1.md](../reviews/2026-12-30-review-DEPL-dShippedRelease-1-closing-diff-review-area-c-round1.md) | diff-review | DEPL-dShippedRelease-1 DEPL-dShippedRelease-2 DEPL-dShippedRelease-3 DEPL-dShippedRelease-4 DEPL-dShippedRelease-5 DEPL-dShippedRelease-6 DEPL-dShippedRelease-7 DEPL-dShippedRelease-8 DEPL-dShippedRelease-9 DEPL-dShippedRelease-10 DEPL-dShippedRelease-11 DEPL-dShippedRelease-12 DEPL-dShippedRelease-13 DEPL-dShippedRelease-14 DEPL-dShippedRelease-16 DEPL-dShippedRelease-17 DEPL-dShippedRelease-18 DEPL-dShippedRelease-19 DEPL-dShippedRelease-20 DEPL-dShippedRelease-21 DEPL-dShippedRelease-22 DEPL-dShippedRelease-23 DEPL-dShippedRelease-24 DEPL-dShippedRelease-25 DEPL-dShippedRelease-26 DEPL-dShippedRelease-27 DEPL-dShippedRelease-28 DEPL-dShippedRelease-29 DEPL-dShippedRelease-30 DEPL-dShippedRelease-31 DEPL-dShippedRelease-49 DEPL-dShippedRelease-50 DEPL-dShippedRelease-51 DEPL-dShippedRelease-52 DEPL-dShippedRelease-53 DEPL-dShippedRelease-54 DEPL-dShippedRelease-55 DEPL-dShippedRelease-56 DEPL-dShippedRelease-57 DEPL-dShippedRelease-58 DEPL-dShippedRelease-59 DEPL-dShippedRelease-60 DEPL-dShippedRelease-61 DEPL-dShippedRelease-62 DEPL-dShippedRelease-63 DEPL-dShippedRelease-64 DEPL-dShippedRelease-65 DEPL-dShippedRelease-66 DEPL-dShippedRelease-67 DEPL-dShippedRelease-68 DEPL-dShippedRelease-69 DEPL-dShippedRelease-70 DEPL-dShippedRelease-71 DEPL-dShippedRelease-72 DEPL-dShippedRelease-73 DEPL-dShippedRelease-74 DEPL-dShippedRelease-75 DEPL-dShippedRelease-76 DEPL-dShippedRelease-77 DEPL-dShippedRelease-78 DEPL-dShippedRelease-79 DEPL-dShippedRelease-80 DEPL-dShippedRelease-81 DEPL-dShippedRelease-82 DEPL-dShippedRelease-83 DEPL-dShippedRelease-84 DEPL-dShippedRelease-85 DEPL-dShippedRelease-86 DEPL-dShippedRelease-87 DEPL-dShippedRelease-88 DEPL-dShippedRelease-89 DEPL-dShippedRelease-90 DEPL-dShippedRelease-91 DEPL-dShippedRelease-92 DEPL-dShippedRelease-93 DEPL-dShippedRelease-94 DEPL-dShippedRelease-95 DEPL-dShippedRelease-96 DEPL-dShippedRelease-97 DEPL-dShippedRelease-98 DEPL-dShippedRelease-99 DEPL-dShippedRelease-100 DEPL-dShippedRelease-101 DEPL-dShippedRelease-102 DEPL-dShippedRelease-103 DEPL-dShippedRelease-104 DEPL-dShippedRelease-105 DEPL-dShippedRelease-106 DEPL-dShippedRelease-108 DEPL-dShippedRelease-109 DEPL-dShippedRelease-110 DEPL-dShippedRelease-111 DEPL-dShippedRelease-112 DEPL-dShippedRelease-113 DEPL-dShippedRelease-114 DEPL-dShippedRelease-115 DEPL-dShippedRelease-116 DEPL-dShippedRelease-117 DEPL-dShippedRelease-118 DEPL-dShippedRelease-119 DEPL-dShippedRelease-120 DEPL-dShippedRelease-121 DEPL-dShippedRelease-122 DEPL-dShippedRelease-123 DEPL-dShippedRelease-124 DEPL-dShippedRelease-125 DEPL-dShippedRelease-126 DEPL-dShippedRelease-127 DEPL-dShippedRelease-128 DEPL-dShippedRelease-129 DEPL-dShippedRelease-130 DEPL-dShippedRelease-131 DEPL-dShippedRelease-132 DEPL-dShippedRelease-133 DEPL-dShippedRelease-134 DEPL-dShippedRelease-135 DEPL-dShippedRelease-136 DEPL-dShippedRelease-137 DEPL-dShippedRelease-138 DEPL-dShippedRelease-140 DEPL-dShippedRelease-141 DEPL-dShippedRelease-142 DEPL-dShippedRelease-143 DEPL-dShippedRelease-144 DEPL-dShippedRelease-145 |

<!-- /gen:spec-records -->

## 1. Goal

An adopter's release, environments, rollout, rollback and post-deploy verification are not addressed,
and one adopter built all of it outside gov (`gap-deploy-01`). This unit builds promotion after
landing as an integrations extension point: the `integrations` kit with its adapter header, the
release slot, the seven `release.*` items, and the records they write. E's promotion lease is a
cadence lease named `release/<E>` with its epoch, and every engine adapter's promote and rollback is a
compare-and-swap on E's current deployment id read at the pick, so a stale holder's rollback after a
take-over changes nothing. An engine that cannot compare-and-swap declares that gap and runs only
where `deploy.runs` names the operator.

## 2. Scope (IN)

- **S1** — The kit, by `python tools/playbook/core.py new tool-kit integrations --layer layer.integrations
  --purpose <text>`, a flag the factory requires (DEPL-dShippedRelease-10 S4): `tools/integrations/kit.toml`,
  `requires = ["loop", "runtime", "unattended"]`,
  the last because S6 and S11 call the driver and neither other kit requires it, holding `adapters.py`, `release.py`, `release_fixture.py` and `README.md`. The
  version module the factory writes is folded into `adapters.py`, which the descriptor's `version_from` names. No clause of the 31 names
  the kit and v2's `layer-expansions.md:327` does, so this unit creates it (scout C disagreement 8).
  Observed by AC1.
- **S2** — The header factory (I11). `check_adapter_header(row)` in `tools/integrations/adapters.py`
  returns the reason it refuses a row, or None: `kind` outside `ADAPTER_KINDS`, or an empty `grant`,
  `witness-source`, `probe`, `run` or `fallback`; `grant.secret` is the `secret` field, read where
  TOOL-dWellOiledMachine-17 S1 nests it and never copied. A `deploy-engine` row needs `cas`. `python
  adapters.py --check` runs it over every `[[adapter]]` row of `tools/runtime/points.toml` carrying a
  `kind`, which no landed row does, and `python adapters.py new <point> <name> --kind <k> …` appends a conforming row and
  refuses a non-conforming one. `ADAPTER_KINDS` opens as `deploy-engine`, `verify` and
  `release-runner`; each later kind joins in its own unit. The header's `probe` is the adapter's own argv,
  apart from `grant.probe`, the scope probe `tools/runtime/grants.py#check_adapter_grant` grades, and a new
  row carries the `tenancy`, `retention` and `region` that `tools/runtime/points.py#check_points` demands. A
  probe's failed read is a dead probe,
  never green (`tools/run-gates/remote_verdict.py#read_held_runs`, the shape it extracts).
  Observed by AC2.
- **S3** — The slot, `point.flow.release` in `tools/runtime/points.toml`, the spelling
  KICK-dKeptSession-1 §4 and DEPL-dShippedRelease-6 read. Its `[[point]]` row is landed and
  `layer.integrations` in `tools/playbook/layers.toml` already lists it in `uses`, so this unit writes its
  `contract` alone, S5's verbs. A `[[adapter]]` row `name =
  "release-runner"`, `kind = "release-runner"`, `kit = "integrations"`, `anchor = "release.py"`, `run =
  ["{python}", "{tool}", "tick"]`, filled as a command adapter's is, by `tools/runtime/supervise.py#render_adapter_argv`.
  `run_release_slot(sha, root)` in `tools/loop/deploy_items.py`, on `deploy.core`'s green route, runs
  each `release-runner` row detached and prints `release slot — <n> runner(s)`. A core read of a core
  point, so no core file names this kit, and with no row it prints `0 runner(s)`. Observed by AC3.
- **S4** — The environments. `read_environments(root)` in `release.py` reads
  `read_policy_value("release.environments", root)`, its order the promotion order, and refuses by
  `check_environment_name` a name `git check-ref-format` rejects as a ref segment, which the row's
  regex admits (`a..b`, `x.lock`), and a name spelled as a day, whose lease S13's row holds. Each environment's values are three catalogue pattern rows in
  `tools/policy/catalogue.toml`, `release.env.<environment>.engine`, `.verify` and `.production`
  (§4 "The rows"). A listed name with no `engine` or `verify` refuses naming the key. Environment
  names are policy, never `tools/runtime/points.toml`, which update overwrites (pin C11). An empty
  list runs nothing. The three rows join the `never` list of `tools/policy/presets.toml` beside
  `release.environments`, since a preset names no environment and its check demands a value of every other
  row, and `memory/project/unnamed-keys.txt` by its ledger's widen route, since no clause names them.
  Observed by AC4.
- **S5** — The engine contract (I12), every `deploy-engine` row's `run` taking `read-current <E>`,
  `promote <E> <sha> --expect <id>`, `rollback <E> <sha> --expect <id>` and `read-back <E> <sha>`, and
  exiting 0 done, 2 refused, 3 compare-and-swap refused, 4 unreachable. `run_engine_verb(row, verb,
  args)` in `release.py` is the one caller. Observed by AC5.
- **S6** — `release.pick`, `run_release_pick(E, root)`. A lock file, `<common-dir>/release/<E>.lock`, keeps two
  runs of one node apart, since two ticks of one session read one lease as their own. The pick runs the `probe` of
  E's engine and of its verify adapter, and refuses on a dead one before it asks for the lease.
  It takes E's promotion lease by `unattended.sh
  --lease acquire run release <E>`, a `live-holder` refusal printing `release — <E> · skip · held
  elsewhere`, a stale holder, whose refusal is the same word with the tail `stale, so --lease take-over takes
  it`, taken by `--lease take-over run release <E>` (pin C11). It walks
  `read_landing` over the default branch's first-parent line, newest first, and stops at the newest commit with a
  release record in E, whatever its outcome, since a pick under it would promote an older commit over it. Of the
  commits above, it picks the newest landed SHA with a green `read_core_verdict` (DEPL-dShippedRelease-13 S3); for
  the second environment on it picks
  only among SHAs verified in the environment before. Where the record the walk stops at reads `halted`, S10 says
  when E is refused. Under the lease it reads `read-current <E>` and
  writes `<common-dir>/release/<E>.pick`, the SHA, the id and the epoch. None to pick releases the
  lease with no `--as` and prints `nothing`. Observed by AC6.
- **S7** — The approvals. `read_policy_value("deploy.promotion", root)`: `auto-on-green` passes every
  environment through `release.approve-auto`; `owner-approves-each` raises
  `raise_owner_item("release-approval", …)` for every environment, and `owner-approves-prod` for one
  whose `.production` is true, every other passing auto. A refusal is `release.record` with outcome
  `held`. An open item exits 3 and the next tick reads the answer. Every item of this unit is
  `tools/runtime/owner_items.py#raise_owner_item` with the build the landing record's `builds` names first, the
  key `<sha8> <E>`, to which S9's `release-retry` alone adds the word `verify`, so the answer to a promotion is never
  read as a verify's, and as its recommended option the one that moves nothing in E (§8 F9). Observed by AC7.
- **S8** — `release.promote`, `run_release_promote(E, root)`: `promote <E> <sha> --expect <id>` with the
  id read at the pick. Exit 3 prints `release — <E> · stale · compare-and-swap refused`, and it
  records nothing and releases nothing, the stale holder's effect void as a fenced push's is, the
  lease's new holder running E. Exit 2 or 4 retries once, then raises `release-retry`, answered as
  `run.on-owner-question` says: retry again, or `release.record`, outcome `unverified`. A row whose
  `cas` is `none` refuses unless `deploy.runs` is `operator`, naming the gap. Observed by AC5, AC8.
- **S9** — `release.verify`, `run_release_verify(E, root)`: E's `verify` adapter, `<run> <E> <sha>`, exit
  0 green to `release.record`, 1 red to `release.route`, 3 needing judgment, anything else a dead probe
  raising `release-retry` under the key `<sha8> <E> verify`: verify again, or `release.record`, outcome `unverified`. On 3 the output goes
  to `<common-dir>/release/<E>.verify`, the item prints `needs judgment` and exits 3, and `python
  release.py judge <E> <sha> <answer>` takes `gov-deployer`'s `verify` return (DEPL-dShippedRelease-23
  S4): `real-failure` routes as red, `probe-failure` as a dead probe, `undecided` raises the item.
  Observed by AC9.
- **S10** — `release.route`, `run_release_route(E, root)`, by
  `read_policy_value("deploy.on-verify-fail", root)`, writing its route into the release record's `route`
  key, the routing record of this item (§8 F10). `roll-forward` files
  the ask and ends `rolled-forward`. `rollback-and-ask` reads E's last verified SHA from E's release
  records, runs `rollback <E> <that sha> --expect <current id>`, the same compare-and-swap, re-verifies
  and files the ask, ending `rolled-back` where that verify is green. It ends `halted` where there is no verified
  SHA, where that verify is not green, where the engine refused or did not answer twice, and where `deploy.runs` is
  `operator`, under which no pass runs the rollback. `halt-and-alert` ends `halted`. Each `halted`
  raises `release-halted`, and `release.pick` refuses E until that item is answered `resume`: answered
  `keep-halted`, by the owner or by silence, it holds E as an open one does. Each ask is
  `python intake.py file --origin cadence --filer item.release.route` with the text
  `release-verify-failed <sha> <E>`, so its key is that reading and (SHA, E). Observed by AC10.
- **S11** — `release.record`, `run_release_record(E, root)`, idempotent: `write_release(sha, environment,
  fields, root)` writes one record per (SHA, environment) at `derive_release_ref(sha, environment)`
  by the driver's `write_gov_ref`, sourced as `tools/loop/breakpoints.py#run_sourced` sources it, so the record
  door scans the write, judging no writer of a namespace it does not list, then releases E's lease with no `--as`, a hand-over. `verified` goes on to the next environment. A
  `verified` at the last environment, or any other outcome, writes the exit record
  `refs/gov/release-exit/<sha>` by `write_release_exit` (I13), keys `sha`, `outcome`, `environment`
  and `release-id`, the record's commit. `python release.py record <sha> <environment> --outcome <o>` is
  `write_release`'s verb, which DEPL-dShippedRelease-27's publication calls. Observed by AC11.
- **S12** — `deploy.runs`, `read_policy_value("deploy.runs", root)`. `landing-node`: the node's tick
  runs the pass. `adopter-ci`: the node's tick prints `release — adopter-ci` and runs nothing, the
  adopter's job running `release.py tick --ci`, refused under any other value, and the outcome read
  back by SHA through `read_release`. `operator`: `release.promote` raises `release-operator`, the
  owner runs the engine and answers, and `read-back <E> <sha>` confirms before `release.verify`.
  Observed by AC8, AC12.
- **S13** — The wake (§8 F2): S3's slot on a green `deploy.core`, and a `point.cadence-items` row `release`
  (TOOL-dWellOiledMachine-59 S1), `host-key = "run.host"`, `period = "daily"`, `events` its record events, `kit`, `anchor` and `run` those of S3's row, the
  point's first row, so
  a SHA whose node died, and every pass under the default `at-landing`, is reached with no build
  lease. `run_release_tick(root)` runs one pass per listed environment in order, each under its own
  lease and S6's lock. The row's own daily lease is `run/release/<day>`, the ref an environment of that name would
  hold. `tools/runtime/cadence.py#run_cadence_row` fills a row's `run` by S3's `render_adapter_argv` once
  `check_cadence_row` admits the row, before it reads the host key, the period or a lease, and a row whose kit is not
  installed prints `not installed` and takes no lease. Observed by AC13.
- **S14** — The items: seven `[[item]]` rows in `tools/loop/loop.toml`, `step = "none"`, `actor`
  `command:release.<name>`, `owner = "dShippedRelease"`, transcribed from `layer-expansions.md:385-393`,
  their first `needs = []`, so no core item waits on one, each with the `inputs`, `allowance`, `returns` and
  `witness` a command item declares. `release` joins `tools/loop/loop_lib.py#PROGRAM_SEGMENTS`, and
  `item.release.` the rows `#ROUTE_END` there is admitted on, beside the `kits` segment DEPL-dShippedRelease-10
  S13 adds (§8 F8). Each has a `point.command-adapters` row,
  `class = "idempotent"`, `kit = "integrations"`, `anchor = "release.py"`. Observed by AC14.
  **Readers:** by name: `tools/loop/loop_lib.py`, in `check_program` · by value: `tools/loop/termination.py`, whose
  walk grades each program, and DEPL-dShippedRelease-4's walk of `step.deploy`, which these rows stay out of.
- **S15** — The kinds: `release` and `release-exit` rows in `tools/memory-tree/record-kinds.toml`,
  §4 "The kind rows", `home` the two `refs/gov/` namespaces. A third row, `release-passes`, declares the
  directory `release` under the git common dir, which holds the pick, verify and lock files of S6 and S9 and the logs of
  S3's slot, since `tools/memory-tree/record_kinds.py#check_pockets` reds an entry there no row declares.
  `item.release.route` returns
  `record-kind.routing` (`layer-memory.md:427`), as the landed `item.test.route` does, and no registry row
  moves for it (§8 F10). Observed by AC14.
- **S16** — The keys: the catalogue rows of `deploy.runs`, `deploy.promotion`, `deploy.on-verify-fail`
  and `release.environments` in `tools/policy/catalogue.toml` gain
  `summary` and `usage`, allowed values and defaults verbatim, `python tools/policy/policy.py lists
  --write` drains the four names from `tools/policy/unsummarised-keys.txt`, and `help/reference/policy.md`
  re-renders with each key's anchor, so their four `policy:` rows leave
  `memory/project/docs-undocumented.txt`, which the `docs` leg reds while they stay. Each is read by the literal
  call this section names. Observed by AC15.
- **S17** — The docs: `tools/integrations/README.md`, the adapter author's unit (the header, the
  dead-probe rule, a secret is named and never written) and `help/release.md` with a row in
  `help/README.md`, stating what a release does, each key and how to list an environment. NOT OBSERVED
  by a criterion: prose, read by the memory hygiene leg at the close.

**Build-run preconditions**, each parent's landed at `04fefcde5c`: `core.py new tool-kit` (DEPL-dShippedRelease-10), `--lease`
(TOOL-dPlacedRequest-1, -16, -18), `write_gov_ref` (-11), `points.toml` and the grant check
(TOOL-dWellOiledMachine-20, -17), `point.cadence-items` (-59), `raise_owner_item` (-48), `intake.py`
(-4, -27), `read_items` (TOOL-dDeclaredLoop-12), `record-kinds.toml` (TOOL-dTotalRecall-1),
`layers.toml` (PLAY-dOrderedCharter-16), and this build's `read_landing`, `read_core_verdict`, `gov-deployer`.

## 3. Non-goals (OUT)

- A real engine: DEPL-dShippedRelease-6, with `check_engine_runs`, the static cross-key check. This
  unit's fixture ships a stub engine only.
- The wait on an exit record and the hold: DEPL-dShippedRelease-5, which reads `release-exit`.
- A release retry's draw on the rework budget: DEPL-dShippedRelease-30.
- Publications, a `release` record for `artifact:<url>`: DEPL-dShippedRelease-27, through this unit's writer.
- The re-home of `verdict:remote-ci`, `host:cloud-routine` and notification channels into this kit:
  no clause of the 31 carries them.
- Adapter kinds beyond `deploy-engine`, `verify` and `release-runner`, each its own unit's
  (DEPL-dShippedRelease-19, -22).
- A cadence-items row per environment: `release/<E>` is no such row (pin C11, scout C disagreement 6).

### Edges

- **consumes-from** `DEPL-dShippedRelease-23` — `gov-deployer`, the actor of `release.verify`'s judgment, whose `verify` return `release.py judge` takes
- **consumes-from** `DEPL-dShippedRelease-1` — `read_landing`, the landed SHAs `release.pick` walks
- **consumes-from** `DEPL-dShippedRelease-13` — `read_core_verdict`, the green `release.pick` requires
- **hands-off** `DEPL-dShippedRelease-6` — `check_adapter_header`, which grades its row, and `promote`, the engine verbs it implements and `run_engine_verb` calls
- **hands-off** `DEPL-dShippedRelease-19` — `check_adapter_header`, which grades an import's row
- **hands-off** `DEPL-dShippedRelease-22` — `check_adapter_header`, which grades the mirror's row
- **hands-off** `DEPL-dShippedRelease-5` — `release-exit`, the record that wakes its wait
- **hands-off** `DEPL-dShippedRelease-8` — `tools/integrations/kit.toml`, the kit that unit's files, rows and legs join
- **hands-off** `DEPL-dShippedRelease-30` — `run_release_promote`, the retry site that draws `release-retry`
- **hands-off** `DEPL-dShippedRelease-27` — `record-kind.release`, the kind and `write_release`, the writer a publication uses
- **consumes-from** external — the parent units §2 lists, each landed at `04fefcde5c`
- **hands-off** `DEPL-dShippedRelease-55` — `run_release_pick`, which `derive_pick_floor` bounds (review id 72)
- **hands-off** `DEPL-dShippedRelease-77` — `run_engine_verb`, through which `none` reaches `--expect` (review id 94)
- **hands-off** `DEPL-dShippedRelease-78` — S1, S4, S8, AC5 and its row, which the minors batch repairs (review ids 12, 20, 23, 53, 55, 59, 62, 63, 95, 96)
- **hands-off** `DEPL-dShippedRelease-86` — `run_release_pick` and S10's reader of the last verified SHA, which that unit bounds (review id 86)
- **hands-off** `DEPL-dShippedRelease-91` — S6's `nothing` line and S7's `held`, which that unit reads (review id 5)
- **hands-off** `DEPL-dShippedRelease-105` — S8's exit reading and S10's `halted`, which that unit routes (review id 95)
- **hands-off** `DEPL-dShippedRelease-106` — the text and code which the round-2 minors batch repairs (review ids 37, 76)
- **hands-off** `DEPL-dShippedRelease-124` — `read_release` and S6's tick and lease (round-3 id 67)
- **hands-off** `DEPL-dShippedRelease-125` — the text and code which the round-3 minors batch repairs (round-3 ids 13, 65, 66)
- **hands-off** `DEPL-dShippedRelease-134` — S6's walk of the default branch's first-parent line (round-4 id 55)
- **hands-off** `DEPL-dShippedRelease-144` — S6's walk, which the batch routes through one read (round-5 id 27)

## 4. Design

### Evidence

Read at `04fefcde5c`.

- `tools/unattended/unattended.sh#run_lease_verb` acquires, renews, releases and takes over a run lease,
  `refs/gov/leases/run/<cadence>/<period>`, the cadence held to the tag grammar and the period to any legal ref
  segment, so `release/<E>` is one. `read_held_runs` (`tools/run-gates/remote_verdict.py`) reads
  anonymously, keys by SHA, bounds its read and never reads a dead probe as green.
- `tools/policy/policy.py#read_catalogue_row` refuses a key with no row, and a `<word>`
  segment matches one segment, as `roles.effort.<role>` does.
- `tools/policy/policy.py#check_value` has a `name` and a `pattern` type, so a free token is
  admitted by a regex and a table row is not needed; `#check_shape` there refuses a row whose own type refuses its
  default, so an empty default is admitted by `or`.
- `release.environments`' `item` regex admits `a..b` and `x.lock`, illegal ref
  segments.
- The four rows of S16 carry no `summary` or `usage`, and each name is on
  `tools/policy/unsummarised-keys.txt`.
- `tools/loop/loop_lib.py#check_program` refuses an `item.<segment>.` tag whose segment is no gov step and no
  `PROGRAM_SEGMENTS` member, and `tools/loop/termination.py#check_counted` a cycle of item routes nothing counts.
- `python cadence.py --check` prints `cadence — 0 item(s) registered · unarmed`, exit 2, until S13's row.
- No row of `tools/memory-tree/record-kinds.toml` declares `routing`, whose one writer keeps it in the run
  directory.

### The rows

```toml
# tools/policy/catalogue.toml — new pattern rows, one fact each, no adopter's value
[[key]]
name = "release.env.<environment>.engine"
allowed = { type = "name", item = "[a-z0-9][a-z0-9-]*", or = [""] }
default = ""
owner = "dShippedRelease"
summary = "The deploy-engine adapter that promotes into this environment."
usage = 'release.env.staging.engine = "compose-systemd"'

[[key]]
name = "release.env.<environment>.verify"   # the same shape: the verify adapter that judges it
[[key]]
name = "release.env.<environment>.production"
allowed = ["true", "false"]                 # read by owner-approves-prod
default = "false"
```

Filled summaries of S16:

| Key | `summary` | `usage` |
|---|---|---|
| `deploy.runs` | Where a release's actors run: the landing node, the adopter's CI, or the operator by hand. | `deploy.runs = "landing-node"` |
| `deploy.promotion` | Who approves promoting a SHA into an environment. | `deploy.promotion = "auto-on-green"` |
| `deploy.on-verify-fail` | What a failed verify does: roll back and ask, halt and alert, or roll forward. | `deploy.on-verify-fail = "roll-forward"` |
| `release.environments` | The environments a landed SHA is promoted through, in order; empty runs no release. | `release.environments = ["staging", "production"]` |

### The records

```
refs/gov/release/<sha>/<environment segment>     gov-release <sha>/<environment>
  sha · environment · outcome · deployment-id · prior-id · engine · epoch · promotion · route · witness
refs/gov/release-exit/<sha>                      gov-release-exit <sha>
  sha · outcome · environment · release-id
```

`outcome` is one of `verified`, `held`, `rolled-forward`, `rolled-back`, `halted` and `unverified`,
`layer-expansions.md:328`'s six. `derive_release_ref(sha, environment)` spells the segment: a legal
ref segment stands as itself, and any other, `artifact:<url>` among them, becomes `env-` and the first
12 hex of its SHA-256, the `environment` key carrying the name. So DEPL-dShippedRelease-27 needs no
second home.

### The kind rows

```toml
[[record-kind]]
name = "release"
tag = "record.release"
layer = "layer.integrations"
home = "refs/gov/release/*"
id-rule = "<sha>/<environment segment>"
schema = { form = "header", source = "{prefix}/integrations/release.py:RELEASE_FIELDS", fields = [
  "sha", "environment", "outcome", "deployment-id", "prior-id", "engine", "epoch", "promotion", "route", "witness"] }
writer = "release.py record"
readers = []
readers-none = "read by release.py read and the release items, never filled into a work order"
lifecycle = "append-only"
check = "integrations release"
purpose = { text = "one promotion of a landed SHA into one environment, and how it ended", source = "owner" }
```

`release-exit` is the same shape, `home = "refs/gov/release-exit/*"`, `id-rule = "<sha>"`, its four keys
from `RELEASE_EXIT_FIELDS`, its `purpose` its own. `release-passes` has `home =
["<git-common-dir>/release/*"]`, `form = "rows"` with no field, `writer = "release.py"`, `lifecycle = "out"` and
`check = "record-kinds"`, being one node's working files. `readers` holds work-order read keys alone, and `purpose` is
required of every row, as `tools/memory-tree/record_kinds.py` grades them.

### The items

| Item | `outcomes` | Routes |
|---|---|---|
| `item.release.pick` | `skip`, `nothing`, `owed`, `none-owed` | `owed` to approve-owner, `none-owed` to approve-auto, the others `end` |
| `item.release.approve-owner` | `approved`, `refused` | promote; record |
| `item.release.approve-auto` | `pass` | promote |
| `item.release.promote` | `promoted`, `dropped`, `unverified` | verify; `end`; record |
| `item.release.verify` | `green`, `red`, `unverified` | record; route; record |
| `item.release.route` | `rolled-forward`, `rolled-back`, `halted`, `dropped` | record, and `dropped` to `end` |
| `item.release.record` | `next`, `exit`, `dropped` | `end`, the tick's next pass picking for the next environment; `end`; `end` |

`dropped` ends the pass of a holder that was taken over: its compare-and-swap was refused, or its lease no longer
stands when it would record, and it records nothing and releases nothing.

The pick file is a node-local convenience, never authority. A second node has none, reads the lease
as foreign, takes it over when stale, and picks again under a new epoch, reading a new id.

### Inventory

| Minted | Kind | Lexicon cell |
|---|---|---|
| `check_adapter_header`, `read_environments`, `check_environment_name`, `run_engine_verb`, `run_release_pick`, `run_release_promote`, `run_release_verify`, `run_release_route`, `run_release_record`, `run_release_tick`, `run_release_slot`, `write_release`, `read_release`, `write_release_exit`, `derive_release_ref` | functions, `adapters.py`, `release.py`, `deploy_items.py` | `py.function`, each OK by `--suggest` at `04fefcde5c` |
| `ADAPTER_KINDS`, `RELEASE_FIELDS`, `RELEASE_EXIT_FIELDS` | module constants | `py.constant`, screaming |
| `refs/gov/release/`, `refs/gov/release-exit/` | ref namespaces | none |
| `release-approval`, `release-retry`, `release-operator`, `release-halted` | `OWNER_ITEM_KINDS` members | none |
| `integrations adapters`, `integrations release` | legs | none |

### Migration

None: no project lists an environment.

### Rollout

Dark: `release.environments` defaults empty, so `tick` prints `release — no environments` and exits 0.
`build.closes: after-release-verifies` passes KICK-dKeptSession-1's `[[selects]]` row, whose point the core
declares, so with the list empty DEPL-dShippedRelease-5 S1 decides it on the walk.

### Files touched (estimate)

- `tools/integrations/kit.toml` (new), `tools/integrations/adapters.py` (new), `tools/integrations/release.py` (new), `tools/integrations/release_fixture.py` (new), `tools/integrations/README.md` (new)
- `tools/govkit/registry.toml`: the kit's entry, written by `core.py new tool-kit`
- `tools/runtime/points.toml`: S3, S13, S14
- `tools/runtime/owner_items.py`: the four members
- `tools/loop/loop.toml`, `tools/loop/loop_lib.py`: S14
- `tools/loop/deploy_items.py`: `run_release_slot`
- `tools/policy/catalogue.toml`, `tools/policy/unsummarised-keys.txt` and `help/reference/policy.md`: S4, S16
- `memory/project/docs-undocumented.txt`: S16
- `tools/policy/presets.toml` and `memory/project/unnamed-keys.txt`: S4
- `tools/memory-tree/record-kinds.toml`: S15
- `tools/memory-tree/HYGIENE.template.md`, rendered to `memory/HYGIENE.md`: the generated region
- `tools/gate-legs.json`: rendered from the kit's two `[[gate_leg]]` rows
- `help/release.md` (new), `help/README.md`: S17
- `tools/runtime/cadence.py`: S13
- `WIRE-INTO-PROJECT.md`, the kit's section, and `README.md`, its entry
- `help/deploy.md`, `help/loop.md`, `help/runtime.md` and `tools/loop/README.md`: the lines this unit changes the truth of
- `tools/govkit/usage.toml`, `tools/govkit/subject-pins.tsv` and `tools/run-gates/selftest-budgets.txt`: the kit's verbs and legs
- `memory/map/features/integrations.md` (new): the feature dossier

### Alternatives rejected

- **`run_cadence_period` for `release/<E>`.** Rejected by pin C11: `derive_period` cannot produce an
  environment, and a `landed` status reads "already witnessed, run nothing", so a second SHA into E would
  run nothing. Test: TOOL-dWellOiledMachine-13 S6 (scout C disagreement 6).
- **Environment rows in `tools/runtime/points.toml`.** Rejected by pin C11: update overwrites the file
  and a shipped file names no adopter. Test: arm 10 of `tools/govkit/govkit.py#selfcheck`.
- **A new `.governance/environments.toml`.** Rejected: a new install location, veto 2, for values a
  pattern row already admits. Test: `read_catalogue_row`'s wildcard match.
- **A tracked `release` record.** Rejected as DEPL-dShippedRelease-1 rejected one: a post-landing
  commit per promotion, each needing a landing, and a program that outlives the build has no lease to
  land under. Test: the comment of `tools/unattended/unattended.sh#verb_landed`.
- **An eighth item for the role's judgment.** Rejected: v2 lists seven and the packet owns seven. Test:
  `layer-expansions.md:385-393`.

## 5. Production-readiness checklist

- security — deny by default: an empty list runs nothing, a key with no row refuses, an engine with no
  `cas` refuses, and a name illegal as a ref segment refuses at the read. Every adapter runs in its own
  process, a secret by reference resolved into that process alone (TOOL-dWellOiledMachine-17 S4), and
  no record holds a secret: `witness` is a hash of the verify's output, whose file stays node-local.
  This unit adds an outbound surface, each engine's, priced by its Tier-2 review and its `grant`.
- perf / scale — one bounded remote read per environment per tick; a daily row and one slot run per
  green landing.
- error / empty / loading states — nothing to pick, held elsewhere, compare-and-swap refused, dead
  probe and halted each print their own line, and only `verified` goes on.
- observability — one `release — <E> · <what>` line per step; each outcome is on a record a second node reads.
- risks — a daily catch-up leaves a SHA unpromoted for up to a day where its node died. A held-open
  approval holds E's lease, so a later SHA waits: the lease ages to `stale` and the next tick re-picks.
- testing — `release_fixture.py` with a file-backed stub engine and a bare remote.
- migration — none.
- user docs — `help/release.md`, `tools/integrations/README.md`, and the pages §4 "Files touched" lists.

## 6. Acceptance criteria

- **AC1** — When `python core.py new tool-kit integrations --layer layer.integrations` has run at the pass, the
  kit's descriptor is tracked and the kit conformance gate of DEPL-dShippedRelease-10 grades it, exit 0.
  Red when: the kit fails the factory's own gate.
- **AC2** — When `python adapters.py --check` runs over a fixture with a row missing each of `kind`,
  `grant`, `witness-source`, `probe` and `fallback`, and a `deploy-engine` row with no `cas`, it exits 1
  naming each; `python adapters.py new` refuses the same rows and writes a conforming one.
  Red when: a row with no probe registers.
- **AC3** — When `python release_fixture.py --case slot` runs `run_release_slot` with one `release-runner`
  row it prints `1 runner(s)` and the stub runs; with none it prints `0 runner(s)`; and `grep -c
  "import.*integrations" deploy_items.py` prints 0.
  Red when: the core depends on this expansion.
- **AC4** — When `python release_fixture.py --case environments` plants `.governance/policy.toml` with
  `release.environments = ["a..b"]`, the tick refuses naming the name; `["staging"]` with no
  `release.env.staging.engine` refuses naming the key; `[]` prints `no environments`.
  Red when: an illegal segment reaches `--lease`, or an empty list runs anything.
- **AC5** — When `python release_fixture.py --case stale-rollback` lets a holder pick on one clone, takes
  the lease over on the other after the planted age, promotes there, and then runs the stale holder's
  `rollback <E> <sha> --expect <old id>`, the engine exits 3, its state is unchanged, the holder prints
  `dropped · compare-and-swap refused`, and no release record names that rollback; `--expect` read at the
  new pick succeeds.
  Red when: the stale rollback changes the deployment, the clause's seen-red case.
- **AC6** — When `python release_fixture.py --case pick` plants three landed SHAs, the newest with no
  green verdict, it picks the middle one; a second environment picks only a SHA verified in the first;
  a lease held live elsewhere prints `skip · held elsewhere`; none left prints `nothing`.
  Red when: a SHA with no green core verdict is picked.
- **AC7** — When `python release_fixture.py --case approvals` plants each of `deploy.promotion` values
  `auto-on-green`, `owner-approves-prod` and `owner-approves-each` over one environment marked production
  and one not, `auto-on-green` raises no item, `owner-approves-prod` raises one, `owner-approves-each`
  raises two; a refusal writes outcome `held`.
  Red when: a production promote passes under `owner-approves-prod` with no answer.
- **AC8** — When `python release_fixture.py --case no-cas` plants an engine row `cas = "none"`, `deploy.runs`
  `landing-node` refuses naming the gap with the engine untouched, and `.governance/policy.toml` planted
  `deploy.runs = "operator"` raises `release-operator` and goes on after a `read-back`.
  Red when: an engine that cannot compare-and-swap runs off the operator.
- **AC9** — When `python release_fixture.py --case verify` plants a verify adapter exiting 0, 1, 3 and 127,
  each routes as S9 says, and `python release.py judge <E> <sha> real-failure` routes a held judgment as red.
  Red when: a dead probe reads as green, or a judged failure is lost.
- **AC10** — When `python release_fixture.py --case on-fail` plants each of `deploy.on-verify-fail` values
  `roll-forward`, `rollback-and-ask` and `halt-and-alert`, the outcomes read `rolled-forward`, `rolled-back`
  with the last verified SHA restored, and `halted` with one `release-halted` item and a later tick
  refusing E; each files one intake, and re-running files none.
  Red when: a rollback passes no compare-and-swap, or a value routes as another.
- **AC11** — When `python release_fixture.py --case record` passes two environments, one `release` ref per
  environment stands, `refs/gov/release-exit/<sha>` reads `verified` naming the second, the lease reads
  `released`, and a re-run writes nothing; `python release.py record <sha> artifact:https://example.invalid/a
  --outcome verified` writes a ref with an `env-` segment.
  Red when: a pass ends with no exit record, or the lease goes terminal.
- **AC12** — When `python release_fixture.py --case runs` plants `deploy.runs = "adopter-ci"`, the node's tick
  prints `adopter-ci` and promotes nothing, `release.py tick --ci` runs the pass, and `--ci` under
  `landing-node` exits 2.
  Red when: both a node and a CI job can promote under one value.
- **AC13** — When `python cadence.py --check` runs at the pass it counts the `release` row; `python
  release_fixture.py --case wake` runs the tick for a build whose lease is a tombstone and the pass completes.
  Red when: the program needs the build's lease, so it cannot outlive an `at-landing` close.
- **AC14** — When `python loop_lib.py --check`, `python termination.py check` and `python record_kinds.py --check`
  run at the pass, each
  exits 0 with seven `item.release.` rows, in the program `release`, and the two kinds.
  Red when: a row fails the program check, the pass is a cycle nothing counts, or a kind's fields differ from
  its literal.
- **AC15** — When `git grep -cE 'read_policy_value\("(deploy\.runs|deploy\.promotion|deploy\.on-verify-fail|release\.environments)"'`
  runs over `release.py` at the pass it prints at least 4, and `grep -cE '^(deploy\.runs|deploy\.promotion|deploy\.on-verify-fail|release\.environments)$' tools/policy/unsummarised-keys.txt` prints 0, as `grep -cE '^policy:(deploy\.runs|deploy\.promotion|deploy\.on-verify-fail|release\.environments)\b' memory/project/docs-undocumented.txt` does.
  Red when: an owned key has no literal reader, or its name stays on either list.

## 7. Gates

`memory hygiene` · `kit/dogfood doc parity` · `policy check` · `policy fixtures` · `unattended kit gate` · `spec tokens (a spec's own names resolve)` · `lexicon naming predicates` · `kit version markers` · `recall floor` · `recall floor arms` · `run-gates canary` · `run-gates gov canary` · `measure-legs selftest` · `govkit selftest` · `govkit refusal join` · `govkit acceptance matrix` · `playbook render selftest` · `adopt instructions selftest` · `runtime session-binding fixtures` · `runtime workspace fixtures` · `commit-keys selftest` · `help reference pages` · `docs` · `integrations adapters` · `integrations release`

New arm: tools/integrations/release_fixture.py · covers AC3 AC4 AC5 AC6 AC7 AC8 AC9 AC10 AC11 AC12 AC13 · each `--case` above with a file-backed stub engine, the failing case `stale-rollback` staged by a stub that ignores `--expect` · none

New arm: tools/integrations/adapters.py · covers AC2 · `--check` over the planted rows, the failing case a row with no `probe` · none

## 8. Open questions

- **F1 — How does an environment get its values?** `read_catalogue_row` refuses a key with no row and
  `release.environments` is a list of bare names (scout C disagreement 7). Options: (a) pattern rows
  `release.env.<environment>.*`, the `roles.effort.<role>` precedent; (b) rows in `points.toml`; (c) a
  new file. (b) is overwritten at update and (c) is a new install location. RESOLVED (agent, 2026-10-30,
  delegated): (a), rung 3, read with DEPL-dShippedRelease-6 §8 F3's rows for the engine's values.
  widens: none · relaxes: none · grants: PLAY-dClosedLoop-3 the three `release.env.<environment>` rows,
  the `integrations` kit and the ref namespaces `refs/gov/release/` and `refs/gov/release-exit/`
- **F2 — What wakes `release.*` after a close under `at-landing`?** Options: (a) the slot on `deploy.core`
  green, and a daily `point.cadence-items` row for what that misses; (b) the walk alone, which ends with
  the build; (c) a new wake on the `landed` event, which TOOL-dWellOiledMachine-59's tick does not read.
  (b) fails "the program outlives the build" (`layer-expansions.md:382`) and (c) is a parent's non-goal.
  RESOLVED (agent, 2026-10-30, delegated): (a), rung 3, scout C's fork 4. widens: none · relaxes: none
- **F3 — Where do `release` records live?** Options: (a) refs, per (SHA, environment); (b) tracked files.
  (b) needs a landing per promotion. RESOLVED (agent, 2026-10-30, delegated): (a), rung 3, I13 and pin
  C2's reasoning. widens: none · relaxes: none
- **F4 — Who owns the kit, given no clause names it?** Options: (a) this unit, its first reader, through
  DEPL-dShippedRelease-10's factory; (b) a new unit. The roster is one unit per clause. RESOLVED (agent,
  2026-10-30, delegated): (a), rung 1, pin C1. widens: none · relaxes: none
- **F5 — How does a command item use `gov-deployer`?** Options: (a) the item stays `command`, holds on an
  undecided verify, and takes the role's return through `release.py judge`; (b) an eighth item with a
  role actor. (b) adds a node the packet does not own. RESOLVED (agent, 2026-10-30, delegated): (a),
  rung 3, DEPL-dShippedRelease-23 S4's `verify` return. widens: none · relaxes: none
- **F6 — How is a failed verify's ask filed once the build has closed?** Options: (a) a `cadence` intake
  keyed by the reading's text, whose receipt never ratifies, so `entry.place` routes it to an ask
  (TOOL-dWellOiledMachine-27 S3, S4); (b) a tracked backlog row, needing a landing; (c) an owner item
  alone. RESOLVED (agent, 2026-10-30, delegated): (a), rung 3, the flow's "a failed verify filed as an
  ask" (`2026-10-14-build-PLAY-dClosedLoop-1-flow.md:628`). widens: none · relaxes: none
- **F7 — What does a rollback do with no verified SHA in E?** Options: (a) end `halted` and raise the
  item; (b) roll forward. (b) ignores the key's value. RESOLVED (agent, 2026-10-30, delegated): (a), rung 3.
  widens: none · relaxes: none
- **F8 — Which program holds `item.release.*`?** `check_program` refuses the tag under `step.deploy`, since
  `release` is no gov step. Options: (a) a `release` program segment, each row at `step = "none"`, `end` admitted
  as DEPL-dShippedRelease-10 S13 admits it on a step-less `item.kits.*` row; (b) tags opening `item.deploy.`.
  (b) renames seven nodes this unit carries and puts them in the core walk. Under (a) `item.release.record`
  routes `next` to `end`: a route back to the pick is a cycle nothing counts, and S13's tick already runs one
  pass an environment. RESOLVED (agent, 2026-12-26, delegated): (a), rung 3, `[reuse]`. widens: none ·
  relaxes: none
- **F9 — What does silence decide on a release item?** `raise_owner_item` demands a recommended option, and
  `run.on-owner-silence` applies it past the deadline. Options: (a) recommend the option that moves nothing in
  E: `refuse` on an approval and on an operator's promote, `record-unverified` on a retry, `keep-halted` on a
  halt; (b) recommend the promote; (c) add the kinds to `OWNER_ONLY_KINDS`, which park. (b) promotes to
  production on silence, and (c) parks on a landed run, which the driver refuses until DEPL-dShippedRelease-5
  S11. RESOLVED (agent, 2026-12-26, delegated): (a), rung 3, `[security]`. widens: none · relaxes: none
- **F10 — Where does the routing record live?** The registry holds no `routing` row to gain a writer. Options:
  (a) the release record's `route` key, the item returning `record-kind.routing` as `item.test.route` does;
  (b) a registry row for `routing` written here. (b) declares the kind of dWitnessedBar's run-directory file,
  whose home and check are that build's. RESOLVED (agent, 2026-12-26, delegated): (a), rung 3. widens: none ·
  relaxes: none

## 9. Revision log

- rev-1 · 2026-10-30 · initial draft, from the packet's Items 15, `gap-deploy-01`, `layer-expansions.md:296-423`,
  flow-steps:498-503, pins C1 and C11, shared interfaces I11, I12 and I13, and scout C's row and
  disagreements 1, 6, 7, 8 and 17.
- rev-2 · 2026-10-30 · §3 · the Edges gain the mirror of each edge the round-1 spec audit's promoted units declare toward this unit (units 55, 77, 78); no scope, design or criterion moved.
- rev-3 · 2026-11-01 · §3 · the Edges gain the mirror of each edge the round-2 spec audit's promoted units declare toward this unit (units 86, 91, 105, 106); no scope, design or criterion moved.
- rev-4 · 2026-11-01 · §3 · the Edges gain the mirror of each edge the round-3 spec audit's promoted units declare toward this unit (units 124, 125); no scope, design or criterion moved.
- rev-5 · 2026-11-01 · §3 · the Edges gain the mirror of each edge the round-4 spec audit's promoted units declare toward this unit (units 134); no scope, design or criterion moved.
- rev-6 · 2026-11-01 · §3 · the Edges gain the mirror of each edge the round-5 spec audit's promoted units declare toward this unit (units 144); no scope, design or criterion moved.
- rev-7 · 2026-11-04 · S1, AC1 · the factory `core.py new kit` becomes `core.py new tool-kit` in those items, the build-run preconditions, the files-touched list and the reuse audit. Every plain-prose kit stays. Cause: PLAY-dOrderedCharter-65 renamed the kind, and this is an outside write recorded by dOrderedCharter under `2026-11-04-prompt-PLAY-dOrderedCharter-65-kind-rename-fold-brief`; no other meaning moved.
- rev-8 · 2026-12-26 · §2 S1 to S4, S6, S7, S10, S11 and S13 to S16, §3, §4, §6 AC14, §7, §8 F8, F9 and F10, §10 · re-grounded on HEAD `04fefcde5c`: the parents read as landed, the point row and its layer edge stand already, so S3 narrows to the contract, the item check binds a tag to a program, so S14 takes a `release` segment whose pass ends rather than loops (F8), an owner item needs a recommended option (F9), no `routing` registry row exists (F10), the new policy rows meet the landed shape, preset and unnamed-key checks, the kind rows take the `purpose` the registry requires, `read_held_reds` moved to `remote_verdict.py`, line citations become symbols, and the leg line gains the legs the write set trips, by the brief 2026-12-26-prompt-DEPL-dShippedRelease-1-reground-brief. Correction pass, the same day, §2 S16, §4, §6 AC15, §7: documenting the four keys drains their rows of the docs ledger too.
- rev-9 · 2026-12-27 · §2 S1 to S4, S6, S7, S9, S10, S13 and S15, §4 The kind rows, The items and Files touched, §5 user docs, §7 · the built unit's deviation records folded, each checked against the pass commit `8eacc015fe`: 2026-12-27-build-DEPL-dShippedRelease-15-deviation-920 (`dropped` on the route and record rows), 2026-12-27-build-DEPL-dShippedRelease-15-deviation-921 (a verify's `release-retry` has a key of its own), 2026-12-27-build-DEPL-dShippedRelease-15-deviation-922 (a rollback that cannot be shown to work ends `halted`), 2026-12-27-build-DEPL-dShippedRelease-15-deviation-923 (the kind `release-passes`), 2026-12-27-build-DEPL-dShippedRelease-15-deviation-924 (both rows' `run` is filled as a command adapter's, by `cadence.py` too), 2026-12-27-build-DEPL-dShippedRelease-15-deviation-925 (the walk stops at the newest recorded commit, and a halt ends with `resume`), 2026-12-27-build-DEPL-dShippedRelease-15-deviation-926 (`run` in the header, both probes before the lease, no name spelled as a day, the lock file), 2026-12-27-build-DEPL-dShippedRelease-15-deviation-927 (`--purpose`, and the version in `adapters.py`) and 2026-12-27-build-DEPL-dShippedRelease-15-deviation-928 (the further paths); the leg line gains the kit's two legs, whose guards those paths trip; no status, criterion label or number moved. By the brief 2026-12-27-prompt-DEPL-dShippedRelease-15-fold.

## 10. Reuse audit

The seams are `tools/unattended/unattended.sh#run_lease_verb` (TOOL-dPlacedRequest-1, called directly),
`tools/run-gates/remote_verdict.py#read_held_runs`' shape, the `[[adapter]]` row of `tools/runtime/points.toml`
(TOOL-dWellOiledMachine-20), and the factory `core.py new tool-kit` (DEPL-dShippedRelease-10). The scout's
record, `2026-10-30-build-DEPL-dShippedRelease-3-reuse-scout-c.md`, names no promotion, and none landed since,
so no existing seam fits beyond those. Scout C's row holds at `04fefcde5c`, with one correction to scout C's
interface table: `cas` values are `native`, `built` and `none`, as DEPL-dShippedRelease-6 S7 spells them.
The recall probe's hits were this build's scout record and the night pass's fold of FK-5-6; neither
disagreed with source.

Recall terms used: `python tools/memory-recall/query.py "how does an adopter release through environments with rollback" --terms "release environments deployment promotion rollback compare-and-swap engine adapter verify integrations kit"`
