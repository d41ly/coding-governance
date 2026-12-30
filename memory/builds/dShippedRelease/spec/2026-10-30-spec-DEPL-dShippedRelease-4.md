# DEPL-dShippedRelease-4 — the deploy engine: `deploy.current` to `deploy.close`, `deploy.unlease` and the mailbox it closes

**Status:** CLOSED · rev-9 · 2026-12-27 · node d · Tier-2 · base 04fefcde · streams deployer · order 10 · advances DEPL-dShippedRelease-32

**Carries:** cl-dClosedLoop-0415@032149c3 whole
**Carries:** node:item.deploy.current
**Carries:** node:item.deploy.mandate
**Carries:** node:item.deploy.notify
**Carries:** node:item.deploy.snapshot
**Carries:** node:item.deploy.unlease
**Carries:** node:item.deploy.close
**Carries:** node:record-kind.comparison

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-10-30-build-DEPL-dShippedRelease-1-agent-ledger.md](../build/2026-10-30-build-DEPL-dShippedRelease-1-agent-ledger.md) | log | DEPL-dShippedRelease-1 DEPL-dShippedRelease-2 DEPL-dShippedRelease-3 DEPL-dShippedRelease-5 DEPL-dShippedRelease-6 DEPL-dShippedRelease-7 DEPL-dShippedRelease-8 DEPL-dShippedRelease-9 DEPL-dShippedRelease-10 DEPL-dShippedRelease-11 DEPL-dShippedRelease-12 DEPL-dShippedRelease-13 DEPL-dShippedRelease-14 DEPL-dShippedRelease-15 DEPL-dShippedRelease-16 DEPL-dShippedRelease-17 DEPL-dShippedRelease-18 DEPL-dShippedRelease-19 DEPL-dShippedRelease-20 DEPL-dShippedRelease-21 DEPL-dShippedRelease-22 DEPL-dShippedRelease-23 DEPL-dShippedRelease-24 DEPL-dShippedRelease-25 DEPL-dShippedRelease-26 DEPL-dShippedRelease-27 DEPL-dShippedRelease-28 DEPL-dShippedRelease-29 DEPL-dShippedRelease-30 DEPL-dShippedRelease-31 DEPL-dShippedRelease-49 DEPL-dShippedRelease-50 DEPL-dShippedRelease-51 DEPL-dShippedRelease-52 DEPL-dShippedRelease-53 DEPL-dShippedRelease-54 DEPL-dShippedRelease-55 DEPL-dShippedRelease-56 DEPL-dShippedRelease-57 DEPL-dShippedRelease-58 DEPL-dShippedRelease-59 DEPL-dShippedRelease-60 DEPL-dShippedRelease-61 DEPL-dShippedRelease-62 DEPL-dShippedRelease-63 DEPL-dShippedRelease-64 DEPL-dShippedRelease-65 DEPL-dShippedRelease-66 DEPL-dShippedRelease-67 DEPL-dShippedRelease-68 DEPL-dShippedRelease-69 DEPL-dShippedRelease-70 DEPL-dShippedRelease-71 DEPL-dShippedRelease-72 DEPL-dShippedRelease-73 DEPL-dShippedRelease-74 DEPL-dShippedRelease-75 DEPL-dShippedRelease-76 DEPL-dShippedRelease-77 DEPL-dShippedRelease-78 DEPL-dShippedRelease-79 DEPL-dShippedRelease-80 DEPL-dShippedRelease-81 DEPL-dShippedRelease-82 DEPL-dShippedRelease-83 DEPL-dShippedRelease-84 DEPL-dShippedRelease-85 DEPL-dShippedRelease-86 DEPL-dShippedRelease-87 DEPL-dShippedRelease-88 DEPL-dShippedRelease-89 DEPL-dShippedRelease-90 DEPL-dShippedRelease-91 DEPL-dShippedRelease-92 DEPL-dShippedRelease-93 DEPL-dShippedRelease-94 DEPL-dShippedRelease-95 DEPL-dShippedRelease-96 DEPL-dShippedRelease-97 DEPL-dShippedRelease-98 DEPL-dShippedRelease-99 DEPL-dShippedRelease-100 DEPL-dShippedRelease-101 DEPL-dShippedRelease-102 DEPL-dShippedRelease-103 DEPL-dShippedRelease-104 DEPL-dShippedRelease-105 DEPL-dShippedRelease-106 DEPL-dShippedRelease-108 DEPL-dShippedRelease-109 DEPL-dShippedRelease-110 DEPL-dShippedRelease-111 DEPL-dShippedRelease-112 DEPL-dShippedRelease-113 DEPL-dShippedRelease-114 DEPL-dShippedRelease-115 DEPL-dShippedRelease-116 DEPL-dShippedRelease-117 DEPL-dShippedRelease-118 DEPL-dShippedRelease-119 DEPL-dShippedRelease-120 DEPL-dShippedRelease-121 DEPL-dShippedRelease-122 DEPL-dShippedRelease-123 DEPL-dShippedRelease-124 DEPL-dShippedRelease-125 DEPL-dShippedRelease-126 DEPL-dShippedRelease-127 DEPL-dShippedRelease-128 DEPL-dShippedRelease-129 DEPL-dShippedRelease-130 DEPL-dShippedRelease-131 DEPL-dShippedRelease-132 DEPL-dShippedRelease-133 DEPL-dShippedRelease-134 DEPL-dShippedRelease-135 DEPL-dShippedRelease-136 DEPL-dShippedRelease-137 DEPL-dShippedRelease-138 DEPL-dShippedRelease-140 DEPL-dShippedRelease-141 DEPL-dShippedRelease-142 DEPL-dShippedRelease-143 DEPL-dShippedRelease-144 DEPL-dShippedRelease-145 DEPL-dShippedRelease-178 DEPL-dShippedRelease-179 |
| [2026-10-30-build-DEPL-dShippedRelease-1-reuse-scout-a.md](../build/2026-10-30-build-DEPL-dShippedRelease-1-reuse-scout-a.md) | research | DEPL-dShippedRelease-1 DEPL-dShippedRelease-2 DEPL-dShippedRelease-5 DEPL-dShippedRelease-13 DEPL-dShippedRelease-14 |
| [2026-10-30-build-DEPL-dShippedRelease-1-spec-stage-returns.md](../build/2026-10-30-build-DEPL-dShippedRelease-1-spec-stage-returns.md) | research | DEPL-dShippedRelease-1 DEPL-dShippedRelease-2 DEPL-dShippedRelease-3 DEPL-dShippedRelease-5 DEPL-dShippedRelease-6 DEPL-dShippedRelease-7 DEPL-dShippedRelease-8 DEPL-dShippedRelease-9 DEPL-dShippedRelease-10 DEPL-dShippedRelease-11 DEPL-dShippedRelease-12 DEPL-dShippedRelease-13 DEPL-dShippedRelease-14 DEPL-dShippedRelease-15 DEPL-dShippedRelease-16 DEPL-dShippedRelease-17 DEPL-dShippedRelease-18 DEPL-dShippedRelease-19 DEPL-dShippedRelease-20 DEPL-dShippedRelease-21 DEPL-dShippedRelease-22 DEPL-dShippedRelease-23 DEPL-dShippedRelease-24 DEPL-dShippedRelease-25 DEPL-dShippedRelease-26 DEPL-dShippedRelease-27 DEPL-dShippedRelease-28 DEPL-dShippedRelease-29 DEPL-dShippedRelease-30 DEPL-dShippedRelease-31 |
| [2026-10-30-build-DEPL-dShippedRelease-4-deviation-41.md](../build/2026-10-30-build-DEPL-dShippedRelease-4-deviation-41.md) | deviation | — |
| [2026-10-30-build-DEPL-dShippedRelease-4-deviation-42.md](../build/2026-10-30-build-DEPL-dShippedRelease-4-deviation-42.md) | deviation | — |
| [2026-11-03-build-DEPL-dShippedRelease-1-crosscheck-returns.md](../build/2026-11-03-build-DEPL-dShippedRelease-1-crosscheck-returns.md) | research | DEPL-dShippedRelease-1 DEPL-dShippedRelease-95 |
| [2026-11-03-build-DEPL-dShippedRelease-1-parents-crosscheck.md](../build/2026-11-03-build-DEPL-dShippedRelease-1-parents-crosscheck.md) | research | DEPL-dShippedRelease-1 |
| [2026-11-03-build-DEPL-dShippedRelease-1-reground-returns.md](../build/2026-11-03-build-DEPL-dShippedRelease-1-reground-returns.md) | research | DEPL-dShippedRelease-1 |
| [2026-11-03-build-DEPL-dShippedRelease-4-deviation-43.md](../build/2026-11-03-build-DEPL-dShippedRelease-4-deviation-43.md) | deviation | — |
| [2026-12-26-build-DEPL-dShippedRelease-1-role-metrics.tsv](../build/2026-12-26-build-DEPL-dShippedRelease-1-role-metrics.tsv) | log | DEPL-dShippedRelease-1 DEPL-dShippedRelease-2 DEPL-dShippedRelease-3 DEPL-dShippedRelease-5 DEPL-dShippedRelease-6 DEPL-dShippedRelease-7 DEPL-dShippedRelease-8 DEPL-dShippedRelease-9 DEPL-dShippedRelease-10 DEPL-dShippedRelease-11 DEPL-dShippedRelease-12 DEPL-dShippedRelease-13 DEPL-dShippedRelease-14 DEPL-dShippedRelease-15 DEPL-dShippedRelease-16 DEPL-dShippedRelease-17 DEPL-dShippedRelease-18 DEPL-dShippedRelease-19 DEPL-dShippedRelease-20 DEPL-dShippedRelease-21 DEPL-dShippedRelease-22 DEPL-dShippedRelease-23 DEPL-dShippedRelease-24 DEPL-dShippedRelease-25 DEPL-dShippedRelease-26 DEPL-dShippedRelease-27 DEPL-dShippedRelease-28 DEPL-dShippedRelease-29 DEPL-dShippedRelease-30 DEPL-dShippedRelease-31 DEPL-dShippedRelease-49 DEPL-dShippedRelease-50 DEPL-dShippedRelease-51 DEPL-dShippedRelease-52 DEPL-dShippedRelease-53 DEPL-dShippedRelease-54 DEPL-dShippedRelease-55 DEPL-dShippedRelease-56 DEPL-dShippedRelease-57 DEPL-dShippedRelease-58 DEPL-dShippedRelease-59 DEPL-dShippedRelease-60 DEPL-dShippedRelease-61 DEPL-dShippedRelease-62 DEPL-dShippedRelease-63 DEPL-dShippedRelease-64 DEPL-dShippedRelease-65 DEPL-dShippedRelease-66 DEPL-dShippedRelease-67 DEPL-dShippedRelease-68 DEPL-dShippedRelease-69 DEPL-dShippedRelease-70 DEPL-dShippedRelease-71 DEPL-dShippedRelease-72 DEPL-dShippedRelease-73 DEPL-dShippedRelease-74 DEPL-dShippedRelease-75 DEPL-dShippedRelease-76 DEPL-dShippedRelease-77 DEPL-dShippedRelease-78 DEPL-dShippedRelease-79 DEPL-dShippedRelease-80 DEPL-dShippedRelease-81 DEPL-dShippedRelease-82 DEPL-dShippedRelease-83 DEPL-dShippedRelease-84 DEPL-dShippedRelease-85 DEPL-dShippedRelease-86 DEPL-dShippedRelease-87 DEPL-dShippedRelease-88 DEPL-dShippedRelease-89 DEPL-dShippedRelease-90 DEPL-dShippedRelease-91 DEPL-dShippedRelease-92 DEPL-dShippedRelease-93 DEPL-dShippedRelease-94 DEPL-dShippedRelease-95 DEPL-dShippedRelease-96 DEPL-dShippedRelease-97 DEPL-dShippedRelease-98 DEPL-dShippedRelease-99 DEPL-dShippedRelease-100 DEPL-dShippedRelease-101 DEPL-dShippedRelease-102 DEPL-dShippedRelease-103 DEPL-dShippedRelease-104 DEPL-dShippedRelease-105 DEPL-dShippedRelease-106 DEPL-dShippedRelease-108 DEPL-dShippedRelease-109 DEPL-dShippedRelease-110 DEPL-dShippedRelease-111 DEPL-dShippedRelease-112 DEPL-dShippedRelease-113 DEPL-dShippedRelease-114 DEPL-dShippedRelease-115 DEPL-dShippedRelease-116 DEPL-dShippedRelease-117 DEPL-dShippedRelease-118 DEPL-dShippedRelease-119 DEPL-dShippedRelease-120 DEPL-dShippedRelease-121 DEPL-dShippedRelease-122 DEPL-dShippedRelease-123 DEPL-dShippedRelease-124 DEPL-dShippedRelease-125 DEPL-dShippedRelease-126 DEPL-dShippedRelease-127 DEPL-dShippedRelease-128 DEPL-dShippedRelease-129 DEPL-dShippedRelease-130 DEPL-dShippedRelease-131 DEPL-dShippedRelease-132 DEPL-dShippedRelease-133 DEPL-dShippedRelease-134 DEPL-dShippedRelease-135 DEPL-dShippedRelease-136 DEPL-dShippedRelease-137 DEPL-dShippedRelease-138 DEPL-dShippedRelease-140 DEPL-dShippedRelease-141 DEPL-dShippedRelease-142 DEPL-dShippedRelease-143 DEPL-dShippedRelease-144 DEPL-dShippedRelease-145 DEPL-dShippedRelease-178 DEPL-dShippedRelease-179 |
| [2026-12-27-build-DEPL-dShippedRelease-4-1-acceptance-ledger.md](../build/2026-12-27-build-DEPL-dShippedRelease-4-1-acceptance-ledger.md) | log | — |
| [2026-12-27-build-DEPL-dShippedRelease-4-deviation-874.md](../build/2026-12-27-build-DEPL-dShippedRelease-4-deviation-874.md) | deviation | — |
| [2026-12-27-build-DEPL-dShippedRelease-4-deviation-875.md](../build/2026-12-27-build-DEPL-dShippedRelease-4-deviation-875.md) | deviation | — |
| [2026-12-27-build-DEPL-dShippedRelease-4-deviation-876.md](../build/2026-12-27-build-DEPL-dShippedRelease-4-deviation-876.md) | deviation | — |
| [2026-12-27-build-DEPL-dShippedRelease-4-deviation-877.md](../build/2026-12-27-build-DEPL-dShippedRelease-4-deviation-877.md) | deviation | — |
| [2026-12-27-build-DEPL-dShippedRelease-4-deviation-878.md](../build/2026-12-27-build-DEPL-dShippedRelease-4-deviation-878.md) | deviation | — |
| [2026-12-27-build-DEPL-dShippedRelease-4-deviation-879.md](../build/2026-12-27-build-DEPL-dShippedRelease-4-deviation-879.md) | deviation | — |
| [2026-12-27-build-DEPL-dShippedRelease-4-deviation-880.md](../build/2026-12-27-build-DEPL-dShippedRelease-4-deviation-880.md) | deviation | — |
| [2026-12-27-build-DEPL-dShippedRelease-4-deviation-881.md](../build/2026-12-27-build-DEPL-dShippedRelease-4-deviation-881.md) | deviation | — |
| [2026-12-27-build-DEPL-dShippedRelease-4-deviation-882.md](../build/2026-12-27-build-DEPL-dShippedRelease-4-deviation-882.md) | deviation | — |
| [2026-12-27-build-DEPL-dShippedRelease-4-deviation-883.md](../build/2026-12-27-build-DEPL-dShippedRelease-4-deviation-883.md) | deviation | — |
| [2026-12-27-build-DEPL-dShippedRelease-4-deviation-884.md](../build/2026-12-27-build-DEPL-dShippedRelease-4-deviation-884.md) | deviation | — |
| [2026-12-27-build-DEPL-dShippedRelease-4-deviation-885.md](../build/2026-12-27-build-DEPL-dShippedRelease-4-deviation-885.md) | deviation | — |
| [2026-12-27-build-DEPL-dShippedRelease-4-deviation-886.md](../build/2026-12-27-build-DEPL-dShippedRelease-4-deviation-886.md) | deviation | — |
| [2026-12-27-build-DEPL-dShippedRelease-4-widen-18.md](../build/2026-12-27-build-DEPL-dShippedRelease-4-widen-18.md) | widen | — |
| [2026-12-30-build-DEPL-dShippedRelease-1-seen-red.md](../build/2026-12-30-build-DEPL-dShippedRelease-1-seen-red.md) | journal | DEPL-dShippedRelease-1 DEPL-dShippedRelease-3 DEPL-dShippedRelease-6 DEPL-dShippedRelease-7 DEPL-dShippedRelease-8 DEPL-dShippedRelease-9 DEPL-dShippedRelease-10 DEPL-dShippedRelease-11 DEPL-dShippedRelease-15 DEPL-dShippedRelease-16 DEPL-dShippedRelease-17 DEPL-dShippedRelease-19 DEPL-dShippedRelease-20 DEPL-dShippedRelease-21 DEPL-dShippedRelease-22 DEPL-dShippedRelease-23 DEPL-dShippedRelease-24 DEPL-dShippedRelease-26 DEPL-dShippedRelease-27 DEPL-dShippedRelease-31 DEPL-dShippedRelease-66 DEPL-dShippedRelease-69 DEPL-dShippedRelease-102 DEPL-dShippedRelease-122 DEPL-dShippedRelease-125 DEPL-dShippedRelease-126 DEPL-dShippedRelease-128 DEPL-dShippedRelease-143 DEPL-dShippedRelease-179 |
| [2026-10-30-prompt-DEPL-dShippedRelease-1-spec-brief.md](../prompts/2026-10-30-prompt-DEPL-dShippedRelease-1-spec-brief.md) | research | DEPL-dShippedRelease-1 DEPL-dShippedRelease-2 DEPL-dShippedRelease-3 DEPL-dShippedRelease-5 DEPL-dShippedRelease-6 DEPL-dShippedRelease-7 DEPL-dShippedRelease-8 DEPL-dShippedRelease-9 DEPL-dShippedRelease-10 DEPL-dShippedRelease-11 DEPL-dShippedRelease-12 DEPL-dShippedRelease-13 DEPL-dShippedRelease-14 DEPL-dShippedRelease-15 DEPL-dShippedRelease-16 DEPL-dShippedRelease-17 DEPL-dShippedRelease-18 DEPL-dShippedRelease-19 DEPL-dShippedRelease-20 DEPL-dShippedRelease-21 DEPL-dShippedRelease-22 DEPL-dShippedRelease-23 DEPL-dShippedRelease-24 DEPL-dShippedRelease-25 DEPL-dShippedRelease-26 DEPL-dShippedRelease-27 DEPL-dShippedRelease-28 DEPL-dShippedRelease-29 DEPL-dShippedRelease-30 DEPL-dShippedRelease-31 |
| [2026-11-03-prompt-DEPL-dShippedRelease-1-parents-crosscheck.md](../prompts/2026-11-03-prompt-DEPL-dShippedRelease-1-parents-crosscheck.md) | research | DEPL-dShippedRelease-1 DEPL-dShippedRelease-5 DEPL-dShippedRelease-6 DEPL-dShippedRelease-11 DEPL-dShippedRelease-12 DEPL-dShippedRelease-15 DEPL-dShippedRelease-30 DEPL-dShippedRelease-58 DEPL-dShippedRelease-68 DEPL-dShippedRelease-69 DEPL-dShippedRelease-78 DEPL-dShippedRelease-94 DEPL-dShippedRelease-95 DEPL-dShippedRelease-123 DEPL-dShippedRelease-125 DEPL-dShippedRelease-129 DEPL-dShippedRelease-138 DEPL-dShippedRelease-144 |
| [2026-11-03-prompt-DEPL-dShippedRelease-1-parents-reground.md](../prompts/2026-11-03-prompt-DEPL-dShippedRelease-1-parents-reground.md) | research | DEPL-dShippedRelease-1 |
| [2026-11-03-prompt-DEPL-dShippedRelease-4-1-spec-writer.md](../prompts/2026-11-03-prompt-DEPL-dShippedRelease-4-1-spec-writer.md) | journal | — |
| [2026-12-27-prompt-DEPL-dShippedRelease-4-1-prompt-writer.md](../prompts/2026-12-27-prompt-DEPL-dShippedRelease-4-1-prompt-writer.md) | log | — |
| [2026-12-27-prompt-DEPL-dShippedRelease-4-2-spec-writer.md](../prompts/2026-12-27-prompt-DEPL-dShippedRelease-4-2-spec-writer.md) | log | — |
| [2026-12-27-prompt-DEPL-dShippedRelease-4-build-brief.md](../prompts/2026-12-27-prompt-DEPL-dShippedRelease-4-build-brief.md) | research | — |
| [2026-12-27-prompt-DEPL-dShippedRelease-4-fold.md](../prompts/2026-12-27-prompt-DEPL-dShippedRelease-4-fold.md) | research | — |
| [2026-10-30-review-DEPL-dShippedRelease-1-spec-audit-round1.md](../reviews/2026-10-30-review-DEPL-dShippedRelease-1-spec-audit-round1.md) | spec-audit | DEPL-dShippedRelease-10 DEPL-dShippedRelease-21 DEPL-dShippedRelease-23 DEPL-dShippedRelease-31 DEPL-dShippedRelease-11 DEPL-dShippedRelease-12 DEPL-dShippedRelease-1 DEPL-dShippedRelease-2 DEPL-dShippedRelease-13 DEPL-dShippedRelease-14 DEPL-dShippedRelease-15 DEPL-dShippedRelease-6 DEPL-dShippedRelease-27 DEPL-dShippedRelease-5 DEPL-dShippedRelease-30 DEPL-dShippedRelease-3 DEPL-dShippedRelease-25 DEPL-dShippedRelease-7 DEPL-dShippedRelease-16 DEPL-dShippedRelease-20 DEPL-dShippedRelease-17 DEPL-dShippedRelease-28 DEPL-dShippedRelease-29 DEPL-dShippedRelease-18 DEPL-dShippedRelease-24 DEPL-dShippedRelease-8 DEPL-dShippedRelease-26 DEPL-dShippedRelease-19 DEPL-dShippedRelease-22 DEPL-dShippedRelease-9 |
| [2026-12-30-review-DEPL-dShippedRelease-1-closing-diff-review-area-a-round1.md](../reviews/2026-12-30-review-DEPL-dShippedRelease-1-closing-diff-review-area-a-round1.md) | diff-review | DEPL-dShippedRelease-1 DEPL-dShippedRelease-2 DEPL-dShippedRelease-3 DEPL-dShippedRelease-5 DEPL-dShippedRelease-6 DEPL-dShippedRelease-7 DEPL-dShippedRelease-8 DEPL-dShippedRelease-9 DEPL-dShippedRelease-10 DEPL-dShippedRelease-11 DEPL-dShippedRelease-12 DEPL-dShippedRelease-13 DEPL-dShippedRelease-14 DEPL-dShippedRelease-15 DEPL-dShippedRelease-16 DEPL-dShippedRelease-17 DEPL-dShippedRelease-18 DEPL-dShippedRelease-19 DEPL-dShippedRelease-20 DEPL-dShippedRelease-21 DEPL-dShippedRelease-22 DEPL-dShippedRelease-23 DEPL-dShippedRelease-24 DEPL-dShippedRelease-25 DEPL-dShippedRelease-26 DEPL-dShippedRelease-27 DEPL-dShippedRelease-28 DEPL-dShippedRelease-29 DEPL-dShippedRelease-30 DEPL-dShippedRelease-31 DEPL-dShippedRelease-49 DEPL-dShippedRelease-50 DEPL-dShippedRelease-51 DEPL-dShippedRelease-52 DEPL-dShippedRelease-53 DEPL-dShippedRelease-54 DEPL-dShippedRelease-55 DEPL-dShippedRelease-56 DEPL-dShippedRelease-57 DEPL-dShippedRelease-58 DEPL-dShippedRelease-59 DEPL-dShippedRelease-60 DEPL-dShippedRelease-61 DEPL-dShippedRelease-62 DEPL-dShippedRelease-63 DEPL-dShippedRelease-64 DEPL-dShippedRelease-65 DEPL-dShippedRelease-66 DEPL-dShippedRelease-67 DEPL-dShippedRelease-68 DEPL-dShippedRelease-69 DEPL-dShippedRelease-70 DEPL-dShippedRelease-71 DEPL-dShippedRelease-72 DEPL-dShippedRelease-73 DEPL-dShippedRelease-74 DEPL-dShippedRelease-75 DEPL-dShippedRelease-76 DEPL-dShippedRelease-77 DEPL-dShippedRelease-78 DEPL-dShippedRelease-79 DEPL-dShippedRelease-80 DEPL-dShippedRelease-81 DEPL-dShippedRelease-82 DEPL-dShippedRelease-83 DEPL-dShippedRelease-84 DEPL-dShippedRelease-85 DEPL-dShippedRelease-86 DEPL-dShippedRelease-87 DEPL-dShippedRelease-88 DEPL-dShippedRelease-89 DEPL-dShippedRelease-90 DEPL-dShippedRelease-91 DEPL-dShippedRelease-92 DEPL-dShippedRelease-93 DEPL-dShippedRelease-94 DEPL-dShippedRelease-95 DEPL-dShippedRelease-96 DEPL-dShippedRelease-97 DEPL-dShippedRelease-98 DEPL-dShippedRelease-99 DEPL-dShippedRelease-100 DEPL-dShippedRelease-101 DEPL-dShippedRelease-102 DEPL-dShippedRelease-103 DEPL-dShippedRelease-104 DEPL-dShippedRelease-105 DEPL-dShippedRelease-106 DEPL-dShippedRelease-108 DEPL-dShippedRelease-109 DEPL-dShippedRelease-110 DEPL-dShippedRelease-111 DEPL-dShippedRelease-112 DEPL-dShippedRelease-113 DEPL-dShippedRelease-114 DEPL-dShippedRelease-115 DEPL-dShippedRelease-116 DEPL-dShippedRelease-117 DEPL-dShippedRelease-118 DEPL-dShippedRelease-119 DEPL-dShippedRelease-120 DEPL-dShippedRelease-121 DEPL-dShippedRelease-122 DEPL-dShippedRelease-123 DEPL-dShippedRelease-124 DEPL-dShippedRelease-125 DEPL-dShippedRelease-126 DEPL-dShippedRelease-127 DEPL-dShippedRelease-128 DEPL-dShippedRelease-129 DEPL-dShippedRelease-130 DEPL-dShippedRelease-131 DEPL-dShippedRelease-132 DEPL-dShippedRelease-133 DEPL-dShippedRelease-134 DEPL-dShippedRelease-135 DEPL-dShippedRelease-136 DEPL-dShippedRelease-137 DEPL-dShippedRelease-138 DEPL-dShippedRelease-140 DEPL-dShippedRelease-141 DEPL-dShippedRelease-142 DEPL-dShippedRelease-143 DEPL-dShippedRelease-144 DEPL-dShippedRelease-145 |
| [2026-12-30-review-DEPL-dShippedRelease-1-closing-diff-review-area-b-round1.md](../reviews/2026-12-30-review-DEPL-dShippedRelease-1-closing-diff-review-area-b-round1.md) | diff-review | DEPL-dShippedRelease-1 DEPL-dShippedRelease-2 DEPL-dShippedRelease-3 DEPL-dShippedRelease-5 DEPL-dShippedRelease-6 DEPL-dShippedRelease-7 DEPL-dShippedRelease-8 DEPL-dShippedRelease-9 DEPL-dShippedRelease-10 DEPL-dShippedRelease-11 DEPL-dShippedRelease-12 DEPL-dShippedRelease-13 DEPL-dShippedRelease-14 DEPL-dShippedRelease-15 DEPL-dShippedRelease-16 DEPL-dShippedRelease-17 DEPL-dShippedRelease-18 DEPL-dShippedRelease-19 DEPL-dShippedRelease-20 DEPL-dShippedRelease-21 DEPL-dShippedRelease-22 DEPL-dShippedRelease-23 DEPL-dShippedRelease-24 DEPL-dShippedRelease-25 DEPL-dShippedRelease-26 DEPL-dShippedRelease-27 DEPL-dShippedRelease-28 DEPL-dShippedRelease-29 DEPL-dShippedRelease-30 DEPL-dShippedRelease-31 DEPL-dShippedRelease-49 DEPL-dShippedRelease-50 DEPL-dShippedRelease-51 DEPL-dShippedRelease-52 DEPL-dShippedRelease-53 DEPL-dShippedRelease-54 DEPL-dShippedRelease-55 DEPL-dShippedRelease-56 DEPL-dShippedRelease-57 DEPL-dShippedRelease-58 DEPL-dShippedRelease-59 DEPL-dShippedRelease-60 DEPL-dShippedRelease-61 DEPL-dShippedRelease-62 DEPL-dShippedRelease-63 DEPL-dShippedRelease-64 DEPL-dShippedRelease-65 DEPL-dShippedRelease-66 DEPL-dShippedRelease-67 DEPL-dShippedRelease-68 DEPL-dShippedRelease-69 DEPL-dShippedRelease-70 DEPL-dShippedRelease-71 DEPL-dShippedRelease-72 DEPL-dShippedRelease-73 DEPL-dShippedRelease-74 DEPL-dShippedRelease-75 DEPL-dShippedRelease-76 DEPL-dShippedRelease-77 DEPL-dShippedRelease-78 DEPL-dShippedRelease-79 DEPL-dShippedRelease-80 DEPL-dShippedRelease-81 DEPL-dShippedRelease-82 DEPL-dShippedRelease-83 DEPL-dShippedRelease-84 DEPL-dShippedRelease-85 DEPL-dShippedRelease-86 DEPL-dShippedRelease-87 DEPL-dShippedRelease-88 DEPL-dShippedRelease-89 DEPL-dShippedRelease-90 DEPL-dShippedRelease-91 DEPL-dShippedRelease-92 DEPL-dShippedRelease-93 DEPL-dShippedRelease-94 DEPL-dShippedRelease-95 DEPL-dShippedRelease-96 DEPL-dShippedRelease-97 DEPL-dShippedRelease-98 DEPL-dShippedRelease-99 DEPL-dShippedRelease-100 DEPL-dShippedRelease-101 DEPL-dShippedRelease-102 DEPL-dShippedRelease-103 DEPL-dShippedRelease-104 DEPL-dShippedRelease-105 DEPL-dShippedRelease-106 DEPL-dShippedRelease-108 DEPL-dShippedRelease-109 DEPL-dShippedRelease-110 DEPL-dShippedRelease-111 DEPL-dShippedRelease-112 DEPL-dShippedRelease-113 DEPL-dShippedRelease-114 DEPL-dShippedRelease-115 DEPL-dShippedRelease-116 DEPL-dShippedRelease-117 DEPL-dShippedRelease-118 DEPL-dShippedRelease-119 DEPL-dShippedRelease-120 DEPL-dShippedRelease-121 DEPL-dShippedRelease-122 DEPL-dShippedRelease-123 DEPL-dShippedRelease-124 DEPL-dShippedRelease-125 DEPL-dShippedRelease-126 DEPL-dShippedRelease-127 DEPL-dShippedRelease-128 DEPL-dShippedRelease-129 DEPL-dShippedRelease-130 DEPL-dShippedRelease-131 DEPL-dShippedRelease-132 DEPL-dShippedRelease-133 DEPL-dShippedRelease-134 DEPL-dShippedRelease-135 DEPL-dShippedRelease-136 DEPL-dShippedRelease-137 DEPL-dShippedRelease-138 DEPL-dShippedRelease-140 DEPL-dShippedRelease-141 DEPL-dShippedRelease-142 DEPL-dShippedRelease-143 DEPL-dShippedRelease-144 DEPL-dShippedRelease-145 |
| [2026-12-30-review-DEPL-dShippedRelease-1-closing-diff-review-area-c-round1.md](../reviews/2026-12-30-review-DEPL-dShippedRelease-1-closing-diff-review-area-c-round1.md) | diff-review | DEPL-dShippedRelease-1 DEPL-dShippedRelease-2 DEPL-dShippedRelease-3 DEPL-dShippedRelease-5 DEPL-dShippedRelease-6 DEPL-dShippedRelease-7 DEPL-dShippedRelease-8 DEPL-dShippedRelease-9 DEPL-dShippedRelease-10 DEPL-dShippedRelease-11 DEPL-dShippedRelease-12 DEPL-dShippedRelease-13 DEPL-dShippedRelease-14 DEPL-dShippedRelease-15 DEPL-dShippedRelease-16 DEPL-dShippedRelease-17 DEPL-dShippedRelease-18 DEPL-dShippedRelease-19 DEPL-dShippedRelease-20 DEPL-dShippedRelease-21 DEPL-dShippedRelease-22 DEPL-dShippedRelease-23 DEPL-dShippedRelease-24 DEPL-dShippedRelease-25 DEPL-dShippedRelease-26 DEPL-dShippedRelease-27 DEPL-dShippedRelease-28 DEPL-dShippedRelease-29 DEPL-dShippedRelease-30 DEPL-dShippedRelease-31 DEPL-dShippedRelease-49 DEPL-dShippedRelease-50 DEPL-dShippedRelease-51 DEPL-dShippedRelease-52 DEPL-dShippedRelease-53 DEPL-dShippedRelease-54 DEPL-dShippedRelease-55 DEPL-dShippedRelease-56 DEPL-dShippedRelease-57 DEPL-dShippedRelease-58 DEPL-dShippedRelease-59 DEPL-dShippedRelease-60 DEPL-dShippedRelease-61 DEPL-dShippedRelease-62 DEPL-dShippedRelease-63 DEPL-dShippedRelease-64 DEPL-dShippedRelease-65 DEPL-dShippedRelease-66 DEPL-dShippedRelease-67 DEPL-dShippedRelease-68 DEPL-dShippedRelease-69 DEPL-dShippedRelease-70 DEPL-dShippedRelease-71 DEPL-dShippedRelease-72 DEPL-dShippedRelease-73 DEPL-dShippedRelease-74 DEPL-dShippedRelease-75 DEPL-dShippedRelease-76 DEPL-dShippedRelease-77 DEPL-dShippedRelease-78 DEPL-dShippedRelease-79 DEPL-dShippedRelease-80 DEPL-dShippedRelease-81 DEPL-dShippedRelease-82 DEPL-dShippedRelease-83 DEPL-dShippedRelease-84 DEPL-dShippedRelease-85 DEPL-dShippedRelease-86 DEPL-dShippedRelease-87 DEPL-dShippedRelease-88 DEPL-dShippedRelease-89 DEPL-dShippedRelease-90 DEPL-dShippedRelease-91 DEPL-dShippedRelease-92 DEPL-dShippedRelease-93 DEPL-dShippedRelease-94 DEPL-dShippedRelease-95 DEPL-dShippedRelease-96 DEPL-dShippedRelease-97 DEPL-dShippedRelease-98 DEPL-dShippedRelease-99 DEPL-dShippedRelease-100 DEPL-dShippedRelease-101 DEPL-dShippedRelease-102 DEPL-dShippedRelease-103 DEPL-dShippedRelease-104 DEPL-dShippedRelease-105 DEPL-dShippedRelease-106 DEPL-dShippedRelease-108 DEPL-dShippedRelease-109 DEPL-dShippedRelease-110 DEPL-dShippedRelease-111 DEPL-dShippedRelease-112 DEPL-dShippedRelease-113 DEPL-dShippedRelease-114 DEPL-dShippedRelease-115 DEPL-dShippedRelease-116 DEPL-dShippedRelease-117 DEPL-dShippedRelease-118 DEPL-dShippedRelease-119 DEPL-dShippedRelease-120 DEPL-dShippedRelease-121 DEPL-dShippedRelease-122 DEPL-dShippedRelease-123 DEPL-dShippedRelease-124 DEPL-dShippedRelease-125 DEPL-dShippedRelease-126 DEPL-dShippedRelease-127 DEPL-dShippedRelease-128 DEPL-dShippedRelease-129 DEPL-dShippedRelease-130 DEPL-dShippedRelease-131 DEPL-dShippedRelease-132 DEPL-dShippedRelease-133 DEPL-dShippedRelease-134 DEPL-dShippedRelease-135 DEPL-dShippedRelease-136 DEPL-dShippedRelease-137 DEPL-dShippedRelease-138 DEPL-dShippedRelease-140 DEPL-dShippedRelease-141 DEPL-dShippedRelease-142 DEPL-dShippedRelease-143 DEPL-dShippedRelease-144 DEPL-dShippedRelease-145 |

<!-- /gen:spec-records -->

## 1. Goal

A build's Deploy step today ends at the push: `--close` runs before it and `--landed` writes a
terminal claim after it, so nothing runs on the landed tree, the lease goes terminal before the work
is done, and nothing closes a mailbox. This unit builds the core Deploy engine: the items around the
landing, `deploy.unlease` closing each of a build's leases with a terminal tombstone and never
deleting it, the mailbox copied into the build folder before its ref is pruned, and `deploy.close`
recording the transition. "The deploy engine" here is the core `deploy.*` items only: v1's promotion
engine became DEPL-dShippedRelease-6 and -15 (scout A disagreement 15, fork 9).

## 2. Scope (IN)

- **S1** — The walk, `run_deploy_items(slug, sha, root, before, after)` in `tools/loop/deploy_items.py` (pin
  C1), reached as `unattended.sh --deploy run <slug> [<sha>] [--to-land]`. Its order is derived: the rows of
  `tools/loop/loop_lib.py#read_items` whose `step` is `step.deploy`, through `#derive_needs_order` there
  (TOOL-dDeclaredLoop-12), a `needs` entry that is a list read as each of its tags, never typed here.
  `--to-land` walks up to, and not through, `item.deploy.land`; with no flag it walks from the item after
  `item.deploy.land` to `item.deploy.close`. An item on a `[[stand-in]]` row prints `stand-in <owner>` and the
  walk goes on; an item on no such row whose `--deploy` verb the driver does not hold, as
  `item.deploy.recommend` and `item.deploy.released` are until units 58 and 5, prints `unarmed · no --deploy
  <item> · <the row's owner>` and the walk goes on, never as done (§8 F8). `--deploy parents <slug>` runs the
  loop kit's `deploy_items.py parents`, so the walk with `--to-land` stops on a parent that has not landed; its
  adapter row stays DEPL-dShippedRelease-58's. Each item runs through its own `--deploy <item>` verb; every item
  is idempotent, so a re-run or a second node's run resumes by re-running. The first non-zero exit stops the
  walk with that exit, 3 meaning held and not failed. `<sha>`, here and in each item verb that takes one,
  defaults to `tools/unattended/lib-unattended.sh#read_landing_commit` over the build's run-state file, which
  reads a file at `LANDING` alone; under `primary` `--landed` moves that file to `LANDED`, so the walk after it
  is given the commit S10's line prints. Observed by AC1.
- **S2** — `deploy.current`, `unattended.sh --deploy current <slug>` over `run_deploy_current`. It reads
  `read_policy_value("verdict.tree", root)`. Under `prepared-merge` the subject is HEAD and the verdict
  stands when HEAD's first parent is the tip the remote advertises and `python verdict_backends.py read
  --sha <subject>` answers `GREEN` for that tree. Under `build-tip` the subject is the prepared merge's
  second parent and the tip is not compared. It writes a `comparison` record through S3 and exits 0
  for `current`, 1 for `stale`, whose route is row B17, back to Test. Observed by AC2.
- **S3** — The `comparison` record: one commit at `refs/gov/comparison/<sha>` by `build_gov_commit` and
  `write_gov_ref`, header `gov-comparison <sha>`, keys `sha`, `tree`, `verdict-tree`, `tip`, `mode` and
  `result`; a ref, because a tracked record would change the tree it compares (§8 F1). Its row in
  `tools/memory-tree/record-kinds.toml` is §4 "The kind row". Observed by AC2, AC12.
- **S4** — `deploy.mandate`, `unattended.sh --deploy mandate <slug>` over `run_deploy_mandate`. It reads
  `read_policy_value("autonomy", root)`. Under `plan-only` it runs
  `tools/unattended/unattended.sh#check_authorization`, today's stand-in for `plan.exit`'s ratification while
  `item.plan.exit` sits on a stand-in row; a patch or repeat build answers through
  `tools/loop/claim.py#check_patch_ratified` (TOOL-dPlacedRequest-21 S6), `auto` or `ratified` passing. Under
  `three-gates` and `every-stage` it requires that no owner line of `breakpoints.py list` placed `before
  item.deploy.mandate` reads `held`, through `#read_held_gates` of the driver, which `check_owner_gates` reads
  at the close (TOOL-dDeclaredLoop-19 S6). `check_owner_disposition`, the name this item first gave, landed
  as another question, a spent budget's ending.
  Exit 0 with the witness printed, 1 naming what is missing. Observed by AC3.
- **S5** — `deploy.notify`, `unattended.sh --deploy notify <slug> <sha>` over `run_deploy_notify`. The `landed`
  notice rides the landing push (TOOL-dWellOiledMachine-60 S2, S3), so this is a held-id check: for each
  dependent it finds a `landed` message whose subject is `landing <slug>` and body `<sha>`, through
  `read_mailbox`, on any of the build's mail refs. All found prints `notify — <sha8> · already posted`; a
  missing one is built by `--mail landing <slug> <sha>` and pushed by `write_gov_ref`, which an attended landing
  and a `notice — none` push need. `--landed` posts a missing one too
  (`tools/unattended/unattended.sh#write_landed_notices`), so after it this item finds each. For a build whose
  lease reads terminal it posts nothing and prints `notify — <sha8> · the mailbox is closed`: S8 pruned the mail
  refs, and a post there would open a mailbox no lease is left to close. Observed by AC4.
- **S6** — `deploy.snapshot`, `unattended.sh --deploy snapshot <slug>` over `run_deploy_snapshot`: it
  runs the kickoff engine's `manifest-check.sh --card --follow --build <slug> --to landed --terminal`
  (TOOL-dPlacedRequest-2 S5), the engine found as
  `tools/loop/loop_transition.py#write_card_follow` finds it, in the session's own tree; an
  equal snapshot is a no-op and a card store with no `build-folder` selected writes none. The commit
  that writer makes rides S7's landing. Observed by AC5.
- **S7** — The records landing (pin C3), `run_records_landing <slug> <sha>` in `unattended.sh`. It commits the
  mailbox copies as one commit `records(<slug>): landing records for <sha8>` with a `Pass: none` trailer. The
  snapshot and, where S11 finds the close due, the transition each ride in the commit their own writer makes,
  since each writer commits alone and refuses a staged index. One records-only landing carries the three, by
  `$LANDER --prepare --slug <slug>` and `$LANDER --land --slug <slug>`, so it is gated as any landing. It sets
  `GOV_LANDING_NOTICE` to `off` for both calls, on which the driver's `--mail landing` builds no notice: a
  records landing announces nothing, since its own notice would be a message none of its copies holds, the door
  would refuse S8's prune, and each re-run would land and send another. Both calls take the landing ticket
  (TOOL-aQueuedLanding-1), so a lander exit 6, another landing holding it past the wait, reads held, exit 3, as
  unit 59 S3 reads its exit 5. Nothing bypasses the lander. A records landing runs no `deploy.*` item, so it
  raises no second landing record. Nothing to carry prints `records — nothing to land` and exits 0. The tree
  must be clean and on a branch holding `<sha>`, else exit 2 naming which. Observed by AC5, AC7.
- **S8** — The closer, `run_unlease <slug> --as landed|withdrawn` in `unattended.sh`, shared interface I10, the
  one body under `life.unlease` and `deploy.unlease`: the landed
  `tools/unattended/unattended.sh#run_unlease_verb` (TOOL-dWellOiledMachine-58 S9), its writer check, binding,
  unit leases, mailbox and build lease, moved rather than copied. A build lease already terminal is answered
  before the writer check (S17), a unit lease already terminal counts as done and a missing mail ref counts as
  done. Under `--as landed` each unit and build lease is written `landed`, the unit leases through
  `#write_lease_tombstone` there, which takes the status in place of its fixed `withdrawn` and reaches a lease
  another session holds, the build lease through `--lease release build <slug> --as landed`; both come after the
  prunes, so a held records landing leaves every lease as it was. The mailbox's `mailbox-message` records are
  written first by the landed `loop_transition.py mail-records`, each undisposed message's record reading
  `**State:** undisposed`. That verb's `write_undisposed_records` reads a record's fields as the factory writes
  them, as list items, so a message that has its copy gets no second one on a re-run. Every ref is pruned only
  after S7 and only when `git cat-file -e <advertised tip>:<copy>` finds each copy on the default branch, exit 3
  otherwise. Then the unit leases, and last the build lease: the mailbox closes before the tombstone (pin C5,
  deviation 41), because TOOL-dWellOiledMachine-58 S5 needs a live lease to prune. Under `--as withdrawn` the
  order and the copies are that spec's, the unit leases written before the copies, with no records landing.
  Observed by AC6, AC7.
- **S9** — `deploy.unlease`, `unattended.sh --deploy unlease <slug> <sha>`, every write under
  `GOV_DOOR_VERB=deploy.unlease`, runs `run_unlease <slug> --as landed`. `DOOR_CLOSING_VERBS` in
  `tools/memory-tree/gov_record.py` gains `deploy.unlease`, as TOOL-dWellOiledMachine-58 S6 hands this build.
  The tombstone stays: `--lease prune` refuses a build or unit lease (TOOL-dPlacedRequest-16 S7), a queued claim
  replayed against it prints `yield`, the lost compare-and-swap, and writes nothing, since the queue pushes on
  the tip it was queued on and reads no status, and a new `--lease acquire` is refused `tombstone`
  (TOOL-dPlacedRequest-16 S3, S6). Observed by AC6, AC8.
- **S10** — `--landed`'s terminal write ends (pin C4). In `tools/unattended/unattended.sh#verb_landed` the
  in-place arm's status write and the primary arm's, each a `write_claim` of `released` at HEAD `04fefcde5c`
  (S16), write no status: the lease stays live until `deploy.unlease`, so a killed supervisor's build can be
  taken over and closed. The verb prints `next: --deploy run <slug> <sha>` instead, through `print_deploy_next`,
  naming the landed commit because S1's default reads none off a file at `LANDED`; where no loop kit resolves to
  walk, the line names `--lease release build <slug> --as landed`. `--settle`'s write (`#write_settle_claim`) is
  unchanged, an attended hand-off running no walk. The reader `read_claims` and `--claims` need no change:
  `live` ages to `stale` as any live lease does, which is the route a take-over takes. Observed by AC9.
- **S11** — `deploy.close`, `unattended.sh --deploy close <slug> <sha>` over `run_deploy_close`, I10. It runs
  three terms, each one function in `deploy_items.py`: `check_unleased` (`--claims` reads the build lease and
  each unit lease terminal, and no ref under `refs/gov/mail/<slug>/` remains but one whose every message is an
  owner item, which S13 raises after the leases are over, where nothing can prune it), `check_released`, and
  `check_core_settled`, which runs `read_core_settlement` (DEPL-dShippedRelease-13 S9) and adds no rule. All
  holding, it records the transition by `python loop_transition.py record --build <slug> --from deploying --item
  item.deploy.close --outcome closed --witness <sha>`, row T3 of the landed table, the record minting under the
  build's claim ref (layer-memory:325-326) and landing through S7 unless its copy is already on the default
  branch. That writer refuses a move while another build's message to this one reads `open`, exit 1, and the
  verb prints it as `held · transition · <its line>`, exit 3. `[--release-outcome <o>]` adds that outcome as
  `--field release-outcome=<o>`, the "release outcome" flow-steps:446 puts on the transition, a name this unit
  adds to `tools/loop/loop_transition.py#TRANSITION_FIELDS`, which the writer holds every field to. Any term
  failing prints `close — <slug> · held · <term> · <why>`, exit 3, and records nothing. `check_released` reads
  the landing record's `closes`: `at-landing` and `at-landing-maintain-owns` hold; `after-release-verifies`
  reads held, printing the value, until DEPL-dShippedRelease-5 S7 gives the term that value's arm over
  `read_hold_answers`. Observed by AC10.
- **S12** — `--close` and `deploy.close` stay two acts (scout A disagreement 2). `--close` grades the
  Definition of Done on the graded merge before the push, and commits LANDING. `deploy.close` runs
  after the push and `deploy.unlease` and records the transition. Neither calls the other, and neither
  name is spelled for the other in any message. `check_close_due(slug, sha)` is S11's second and third
  terms alone, which S7 asks to decide whether the transition rides the one landing (§8 F3). Observed
  by AC10.
- **S13** — The red landing's wait. S11 held on `check_core_settled` with `open · filed` declares `python
  waits.py declare core-settled <sha> <slug> --on refs/gov/core-verdict/ --seconds <n> --outcome owner-item`,
  `<n>` the `flow.wait-ceiling` hours less the time since the landing record; a `core-settled` row joins
  `tools/runtime/waits.py#WAIT_KINDS`, its `wake` a function of that kit, `run_core_settled_wake(wait)`, as
  every wake there is, running the driver's `--deploy close <slug> <sha>` under TOOL-dWellOiledMachine-18 S4's
  cadence lease because the build holds no lease by then. A wake with the term still open re-declares with the
  remaining seconds, on the same wait id. With no seconds left and the wait reading `raised`, `write_core_wait`
  declares nothing and says that the owner holds it, since a wait declared again with none would be raised at
  every sweep after; a raised ceiling gives seconds again, and the wait is declared again. The landed kit
  refuses that prefix and wakes one id once in its life, so both bounds move by S18. Past the deadline the sweep
  raises the landed `wait-deadline` item, whose options are `keep-waiting` and `default`; what ends the wait is
  an act of the owner's, an exception under `core.exceptions`, which `read_core_settlement` reads, or the budget
  raised. Observed by AC11.
- **S14** — The items armed: the landed rows of `item.deploy.current`, `.mandate`, `.notify`, `.snapshot`,
  `.unlease` and `.close` already carry their witnesses, and of the six only `item.deploy.current` and
  `item.deploy.close` sit on a `[[stand-in]]` row, so those two rows leave `tools/loop/loop.toml`, and the
  case of `tools/loop/loop_table.py`'s self-test that expects `item.deploy.close · stand-in dShippedRelease`
  loses that suffix. The core Deploy items each gain an
  `[[adapter]]` row at `point.command-adapters` in `tools/runtime/points.toml`, `class = "idempotent"`,
  `kit = "unattended"`, `anchor = "unattended.sh"`, `run` `["bash", "{tool}", "--deploy", "<item>",
  "{slug}"]`, so the supervisor runs them through TOOL-dWellOiledMachine-6 S8: this
  unit's six and `deploy.record`, `deploy.distill` and `deploy.core`. The landed `record-door` row, which
  serves `deploy.record` by `gov_record.py` with no argument, gives way to `deploy.record`'s, since the
  supervisor takes the first row serving a name. `{slug}` is a token
  `tools/runtime/supervise.py#run_command_item` fills with the supervisor's build (§8 F9). Observed by AC12.
- **S15** — The docs: `tools/unattended/VERBS.template.md`, rendered to `memory/guides/UNATTENDED-VERBS.md`,
  states the order after the last `--prepare` (`--deploy run <slug> --to-land`, `--close`, `--land`, `--landed`,
  `--deploy run <slug>`), the walk named in place of the loop kit's own `parents` verb because S1's `--deploy
  parents` asks that question on it, and the difference of S12; `tools/unattended/STOPS.template.md`, rendered
  to `memory/guides/UNATTENDED-STOPS.md`, states the lease's life past `--landed`; `help/deploy.md` states the
  items, its `usage:` anchor for `verb:unattended.sh:--deploy` re-taken as this unit's flags move that row, and
  the paragraph of `help/runtime.md` on `--unlease` states what S17 leaves. No kit version is typed: the lander
  mints what a landing owes. NOT OBSERVED by a criterion: prose, read by the memory hygiene leg at the close.
- **S16** — The hand-over at `--landed` undone (§8 F4). TOOL-dPlacedRequest-16 S2 has landed: both
  arms of `tools/unattended/unattended.sh#verb_landed`, the in-place observation and the primary arm's
  staged write, write `released` through `write_claim`, and `#write_settle_claim` maps `landed` and
  `aborted` to `released` for `--settle`. Those two `verb_landed` writes are S10's, which this unit
  ends, so the build lease stays live under both lander modes; `write_settle_claim`'s mapping stays, a settle
  running no walk. The `AC20` arms of `tools/unattended/unattended.test.sh` that read `released` after
  `--landed` read `live`. The build run closes ask row DEPL-dShippedRelease-34 when this unit lands.
  Observed by AC13.
- **S17** — The withdraw path on the one body (§8 F5), extending TOOL-dWellOiledMachine-58 S9's landed
  `unattended.sh --unlease`. `--unlease <slug>` runs `run_unlease <slug> --as withdrawn` under
  `GOV_DOOR_VERB=life.unlease`, and its own body goes, so S8's body serves both verbs; over a `landed` or a
  `withdrawn` build lease it prints `unlease — <slug> · already closed`, exit 0, in place of the line naming
  `deploy.unlease` as unlanded, and before it judges the writer: it writes nothing there, and a second node
  finishing a walk does not hold the lease the first one ended. In `tools/memory-tree/door_fixture.py`, the case
  `closing-build` owes the in-process delete `deleted` only where `--closing` names the verb, so it reads
  `DOOR_CLOSING_VERBS` too, and `--verb deploy.unlease` is owed the deletion S9 admits;
  TOOL-dWellOiledMachine-58 AC4's `not-closing-verb` run names `deploy.record`, a name that tuple never holds.
  The build run closes ask row DEPL-dShippedRelease-35 when this unit lands. Observed by AC14.
  **Readers:** by name: the driver's `--unlease` dispatch arm, which alone calls `run_unlease_verb` ·
  by value: `door_fixture.py`'s cases, which read the line `build lease withdrawn`, and
  `tools/runtime/lifecycle.py`, which reads the exit of `--unlease`, both unchanged by the move.
- **S18** — Two bounds of the landed wait kit moved (§8 F10), in `tools/runtime/waits.py`, S13 being the first
  wait that needs them. `check_on_ref` admits a prefix naming a whole namespace, `refs/gov/<namespace>/`, the
  cache's own still refused. And a wait declared again wakes again: the sweep's cadence lease is
  `run/wake/<wait id>` for a wait's first wake and `run/wake/<wait id>-<n>` for its nth, `<n>` the `woken`
  commits on its chain, because `check_wake_due` reads the one landed lease and never wakes that id twice.
  Observed by AC15.
  **Readers:** by name: `declare_wait`, `run_wait_wakes` ·
  by value: `waits_fixture.py`'s wake case and `lifecycle_fixture.py`, each reading the first wake's lease,
  unchanged.

**Build-run preconditions**, each parent landed at `04fefcde5c` and the three units of this build ordered
before it: TOOL-dWellOiledMachine-58 (the door, `--unlease`), -60 (the landing
notice), -18 (`waits.py`), -6 (command adapters), TOOL-dPlacedRequest-1, -11, -16 (the lease verbs and
tombstones), -2 (the card snapshot), -21 (`check_patch_ratified`), KICK-dKeptSession-5 and -39
(`read_mailbox`, `mailbox-message`), TOOL-dDeclaredLoop-3, -12, -13, -19 (the transition writer, item
rows, stand-ins, gates), TOOL-dWitnessedBar-6 (`verdict_backends.py`), DEPL-dShippedRelease-1, -2, -13.

## 3. Non-goals (OUT)

- `deploy.parents` and `deploy.land`: DEPL-dShippedRelease-11 and -12, the first of which S1's verb only calls. `deploy.record`, `deploy.distill`,
  `deploy.core`: units 1, 2 and 13, which this unit only calls.
- `deploy.released` and the release arm: DEPL-dShippedRelease-5, whose exit 3 under `whole-close` stops
  the walk before `deploy.snapshot`, and whose S7 gives `check_released` its `after-release-verifies` arm.
- Promotion, adapters and environments: DEPL-dShippedRelease-6 and -15.
- `deploy.recommend`: TOOL-dDeclaredLoop-22. The landing review's term: DEPL-dShippedRelease-14.
- The take-over verb itself, which is TOOL-dPlacedRequest-1's; the killed-supervisor case is observed
  by DEPL-dShippedRelease-5, on this unit's walk.
- Enforcing the walk at the lander. `--land` does not read a comparison record: the walk's order is
  the procedure, and the lander stays as DEPL-dShippedRelease-12 leaves it.
- The `--settle` verb's `released` write (`tools/unattended/unattended.sh#write_settle_claim`), and
  `#verb_abort`'s there.

### Edges

- **consumes-from** `DEPL-dShippedRelease-1` — `read_landing`, whose `closes` field `check_released` reads, and `set_landing_field`
- **consumes-from** `DEPL-dShippedRelease-13` — `read_core_verdict` and `read_core_settlement`, which `check_core_settled` runs
- **hands-off** `DEPL-dShippedRelease-14` — `run_unlease` and the close terms, to which that unit adds `check_landing_review`
- **hands-off** `DEPL-dShippedRelease-5` — `run_unlease`, the close verb its wake runs, `check_released`, to which that unit adds the `after-release-verifies` arm, and S18's two bounds of `waits.py`, on which its own wait is declared again
- **consumes-from** external — the parent units §2 lists, each landed at `04fefcde5c`, and TOOL-aQueuedLanding-1's landing ticket, which S7's landing takes
- **consumes-from** external — TOOL-dPlacedRequest-16 S2's `released` writes in `#verb_landed`, which S16 ends, and TOOL-dWellOiledMachine-58 S9's `--unlease` and `door_fixture.py`, which S17 moves onto `run_unlease`
- **hands-off** `DEPL-dShippedRelease-56` — `run_deploy_items`, whose stop rule that unit gives one exception (review id 74)
- **hands-off** `DEPL-dShippedRelease-58` — S14's adapter rows and S15's order, which that unit completes (review id 2)
- **hands-off** `DEPL-dShippedRelease-59` — `run_records_landing`, whose exit 5 that unit routes (review id 3)
- **hands-off** `DEPL-dShippedRelease-68` — `run_deploy_close` and the tombstone, past which that unit lands the late copy (review id 73)
- **hands-off** `DEPL-dShippedRelease-69` — `run_unlease` and `check_unleased`, which that unit teaches a carry-forward landing (review id 75)
- **hands-off** `DEPL-dShippedRelease-78` — `deploy.current` and `run_deploy_close`, which the minors batch repairs (review ids 5, 22, 34, 40, 79, 105)
- **hands-off** `DEPL-dShippedRelease-92` — S6's snapshot commit, which that unit admits to the records landing (review id 6)
- **hands-off** `DEPL-dShippedRelease-95` — `run_unlease` and `check_unleased`, which that unit extends (review id 96)
- **hands-off** `DEPL-dShippedRelease-106` — the text and code which the round-2 minors batch repairs (review ids 78)
- **hands-off** `DEPL-dShippedRelease-108` — `run_deploy_items` and its stop rule (round-3 id 1)
- **hands-off** `DEPL-dShippedRelease-123` — `check_unleased` and `run_unlease` (round-3 id 59)

## 4. Design

### Evidence

Read at `04fefcde5c`.

- `--close` commits LANDING on the graded merge (`tools/unattended/unattended.sh#write_close_commit`),
  and `#verb_landed` there says why a landing needs no record of its own. `DOD_CORE` holds
  `keepalive-reaped` and `records-current`, which TOOL-dDeclaredLoop-11 maps to `item.deploy.unlease`
  and `item.deploy.record`; both are graded by `#verb_close`, before the landing they name, so they
  stay `--close`'s and this unit adds no DoD item.
- `--landed` writes `released` in both arms of `tools/unattended/unattended.sh#verb_landed` at HEAD
  `04fefcde5c`, TOOL-dPlacedRequest-16 S2 landed. A lease's status is one of `live`, `held`, `released`,
  `landed`, `aborted` and `withdrawn`.
- `verb_landed`'s in-place arm stages nothing and writes one log line.
- `item.deploy.close` landed with the outcomes `closed` and `red-wait`, and row T3 of the build table moves
  `deploying` to `landed` on `closed`.
- `python -c` over `tools/runtime/waits.py#check_on_ref` answered `refs/gov/core-verdict/` with `is no ref under
  refs/gov/<namespace>/<name>` at `04fefcde5c`, and `#check_wake_due` there is false once `run/wake/<wait id>`
  reads `landed`, the wait id a digest of kind, record and build that a second declaration shares.
- `render_adapter_argv` in `tools/runtime/supervise.py` fills `{python}`, `{prefix}` and `{tool}` alone, and
  the position engine's answer carries no arguments for a command item, so a row's argv names no build.
- A bar's verdict can be re-read by tree (`gate-verdict/<tree hash>`, TOOL-dWitnessedBar-4). In-place
  `--close` commits on top of the graded merge, so `deploy.current` runs before `--close`, on the
  merge the bar graded. `--to-land` is that order.

### The kind row

```toml
[[record-kind]]
name = "comparison"
tag = "record.comparison"
layer = "layer.runtime"
home = "refs/gov/comparison/*"
id-rule = "<compared sha>"
schema = { form = "header", source = "{prefix}/loop/deploy_items.py:COMPARISON_FIELDS", fields = [
  "sha", "tree", "verdict-tree", "tip", "mode", "result"] }
writer = "unattended.sh --deploy current"
readers = []
readers-none = "the route reads the verb's exit; the record is its witness"
lifecycle = "append-only"
check = "deploy items"
purpose = { text = "whether a verdict still stands for the tree about to land, one per compared commit", source = "owner" }
```

### The one commit

```
core · record · distill · recommend · [landing review] · notify · [released] · snapshot
  → unlease: mail copies written · close due? transition copy written
             → ONE records landing through the lander, one commit per writer, no notice sent
             → copies confirmed on the default branch → refs pruned → unit tombstones → build tombstone
  → close: terms graded again; the transition's copy already on the default branch → closed
```

The mailbox copies are one `Pass: none` commit, and the snapshot and the transition each ride in the commit
`write_card_follow` and `loop_transition.py record` make, neither of which can write into a caller's commit. The
order above is `--as landed`'s; under `--as withdrawn` the unit tombstones come before the copies, as the
landed closer had them.

Where the close is not due at that landing, because a release, a red landing or a review holds it, the
transition's copy cannot exist yet, and `deploy.close` lands it alone when its terms hold. That is
the one case of a second records landing, deviation 42.

The transition written before `check_unleased` holds is a real ordering: for the seconds between S7
and the tombstones the default branch says `landed` with the lease live. A kill there leaves a build
a second node finishes by the same walk, every step idempotent, and `deploy.close` re-grades all three
terms on that walk.

### Inventory

| Minted | Kind | Lexicon cell |
|---|---|---|
| `run_deploy_items`, `run_deploy_current`, `run_deploy_mandate`, `run_deploy_notify`, `run_deploy_snapshot`, `run_deploy_close`, `check_unleased`, `check_released`, `check_core_settled`, `check_close_due` | functions, `deploy_items.py` | `py.function`, each answered OK by `--suggest` at `04fefcde5c` |
| `COMPARISON_FIELDS` | module constant | `py.constant`, screaming |
| `run_unlease`, `run_records_landing`, `print_deploy_next` | shell functions, `unattended.sh` | `sh.function`, OK |
| `run_landing_records`, `write_core_wait` | functions, `deploy_items.py` | `py.function` |
| `GOV_LANDING_NOTICE` | environment variable, set by `run_records_landing` alone | none |
| `--deploy run`, `current`, `mandate`, `parents`, `notify`, `snapshot`, `unlease`, `close` | driver verbs | none |
| `refs/gov/comparison/<sha>` | ref namespace | none |
| `core-settled`, `run_core_settled_wake` | `WAIT_KINDS` member and its wake, `tools/runtime/waits.py` | none; `py.function`, OK |
| `release-outcome` | `TRANSITION_FIELDS` member | none |
| `{slug}` | adapter argv token, `tools/runtime/supervise.py` | none |

### Migration

A build landed before this unit has a terminal claim and no record: `--deploy run` on it exits 1 at
`deploy.record`'s `read_landing_outcome`, and no walk owes it. A build in flight at this unit's landing
lands with a live lease and runs the walk, or its operator runs `--lease release build <slug> --as landed`.

### Rollout

Live at landing for `RUN_CLAIMS` on. `RUN_CLAIMS` off keeps `--landed` as today, with no lease to hold
and every `--deploy` write refusing dark. The walk after the landing prints `deploy — dark: RUN_CLAIMS is off`
and stops, exit 0. With `--to-land` it prints a line that says so and goes on through `current`, `mandate` and
`parents`, which read and need no lease, so no project that keeps leases off lands past a parent unasked.

### Files touched (estimate)

- `tools/loop/deploy_items.py`: S1 to S5, S11, S12
- `tools/loop/deploy_fixture.py`: the cases of §6
- `tools/loop/loop.toml`: S14
- `tools/loop/loop_table.py`: S14's self-test case
- `tools/loop/loop_transition.py`: S11's field, S8's reader of the copies made
- `tools/unattended/unattended.sh`: S1's verb, S6, S7, S8, S9, S10, S17
- `tools/unattended/unattended.test.sh`: the status arms S10 moves
- `tools/memory-tree/gov_record.py`: `DOOR_CLOSING_VERBS`
- `tools/memory-tree/door_fixture.py`: S17's moved case
- `tools/memory-tree/record-kinds.toml`: the `comparison` row
- `tools/memory-tree/HYGIENE.template.md`, rendered to `memory/HYGIENE.md`: the generated region
- `tools/runtime/waits.py`: the `core-settled` row, S18
- `tools/runtime/waits_fixture.py`: S18's case
- `tools/runtime/points.toml`: S14's adapter rows
- `tools/runtime/supervise.py`: S14's token
- `tools/unattended/VERBS.template.md`, rendered to `memory/guides/UNATTENDED-VERBS.md`: S15
- `tools/unattended/STOPS.template.md`, rendered to `memory/guides/UNATTENDED-STOPS.md`: S15
- `help/deploy.md`, `help/runtime.md`: S15

### Alternatives rejected

- **A second closer beside `life.unlease`.** Rejected by `[reuse]`: two bodies for one sequence, the
  drift being who prunes before whom. Test: TOOL-dWellOiledMachine-58 S9 already holds the sequence.
- **`--landed` releasing the lease as TOOL-dPlacedRequest-16 S2 has it.** Rejected by pin C4 and the
  clause cl-dClosedLoop-0508: a hand-over at `--landed` leaves no holder for the post-landing items.
  Test: the killed-supervisor case, a `released` lease being free to any node with no build to finish.
- **Pruning on a local copy.** Rejected by pin C3: a copy in a worktree that dies is gone with the ref.
  Test: S8's `cat-file` probe of the advertised tip.
- **A comparison record in the build folder.** Rejected: it changes the tree it compares, so
  `deploy.current` would read itself stale. Test: S2's own tree comparison.
- **A typed item order in `deploy_items.py`.** Rejected by `[derive]`: the needs graph is the order.
  Test: `derive_needs_order` over the rows TOOL-dDeclaredLoop-12 ships.

## 5. Production-readiness checklist

- security — every lease and mail write goes through the door under `GOV_DOOR_VERB=deploy.unlease`;
  the writer check of S8 refuses a session that does not hold the build lease, save over a lease already over,
  where nothing is written. The records landing
  carries only `memory/builds/<slug>/` paths and is graded by the hook. Copied mail bodies are records
  that sessions wrote; `mailbox-message` keeps each in one fenced block, read as data.
- perf / scale — one extra landing per build, on the docs path where `GATE_DOC_PATHS` declares it; one
  bounded fetch per item.
- error / empty / loading states — a mailbox with no ref counts as done; a build with no dependents
  has no notice; a held close exits 3, not 1.
- observability — one `<item> —` line per verb; `close — held` names the term.
- risks — a live lease past `--landed` with no walk ages to `stale` and is announced at other slugs'
  `--preflight`; `next:` is what prevents it. The window of §4 "The one commit".
- testing — `deploy_fixture.py` over a bare remote and two clones, with a stub bar.
- migration — §4.
- user docs — `help/deploy.md` and the two guides.

## 6. Acceptance criteria

The `engine-` cases below run in the worlds of `engine-walk`, `engine-records`, `engine-landed` and
`engine-close`, which hold every check, each named by its criterion. `--case` takes each other name through
`tools/loop/deploy_fixture.py#CASE_NAMES`, which runs the world it maps to. Two halves are checked in the world of
`engine-landed`, which their criterion's own name does not map to: the `--as withdrawn` run of AC7 and the
`in-place` run of AC13. The `--settle` half of AC13 is read by the arms `tools/unattended/unattended.test.sh`
already held.

- **AC1** — When `python deploy_fixture.py --case engine-walk` runs `--deploy run <slug> <sha>` with a
  planted `needs` edge that swaps two items, the printed item order follows the planted graph, an item
  on a planted `[[stand-in]]` row prints `stand-in`, one with no verb prints `unarmed`, and a stub exit 3
  stops the walk with exit 3; a
  re-run from the top reaches the end.
  Red when: the order is typed, or a held item reads as a failure or as done.
- **AC2** — When `python deploy_fixture.py --case engine-current` runs `--deploy current` on a green
  prepared merge, it exits 0 and `refs/gov/comparison/<sha>` reads `result current`; after a planted
  tip move it exits 1 reading `stale`; with `.governance/policy.toml` planted `verdict.tree = "build-tip"`
  the moved tip reads `current` and `mode build-tip`.
  Red when: a verdict for another tree reads current, or `build-tip` still compares the tip.
- **AC3** — When `python deploy_fixture.py --case engine-mandate` runs `--deploy mandate` under each of
  `autonomy` `plan-only`, `three-gates` and `every-stage` planted, `plan-only` exits 0 on a reachable
  authorization and 1 on none; the other two exit 1 with no disposition record and 0 with one.
  Red when: an owner gate is passed by the plan's authorization alone.
- **AC4** — When `python deploy_fixture.py --case engine-notify` runs `--deploy notify` after a landing
  whose push carried the notice, it prints `already posted` and writes no ref; with the notice planted
  absent it posts one, and a second run posts none.
  Red when: a repeated post makes a second message for one SHA.
- **AC5** — When `python deploy_fixture.py --case engine-records` walks a planted build, the default
  branch gains one records-only landing holding the snapshot, the copies and the transition's copy, and
  `git for-each-ref refs/gov/landing` counts one ref; a second walk lands nothing.
  Red when: a records commit raises a landing record, or a copy reaches the tree outside the lander.
- **AC6** — When `python deploy_fixture.py --case engine-mailbox` plants a build unleased with an
  undisposed message, its copy reading `**State:** undisposed` is on the default branch before the ref
  goes, and with the records landing planted to refuse, `--deploy unlease` exits 3 with the ref still
  on the remote and the build lease still live.
  Red when: the ref is pruned before its marked copy is on the default branch, the clause's second case.
- **AC7** — When `python deploy_fixture.py --case engine-order` records the ref writes of a passing
  `--deploy unlease`, every mail prune precedes the build lease's tombstone, and `--as withdrawn` on a
  second planted build runs no records landing.
  Red when: the tombstone precedes a prune, so the door refuses it.
- **AC8** — When `python deploy_fixture.py --case engine-tombstone` runs `--deploy unlease` and then
  replays a queued claim through `--lease flush`, the replay prints `yield` and writes nothing, `--lease acquire
  build <slug>` after it is refused `tombstone`, `--lease prune` naming the build lease exits 1, and the ref still resolves.
  Red when: a queued claim lands on an unleased build, the clause's first case, or a ref is deleted.
- **AC9** — When `python deploy_fixture.py --case engine-landed` runs `--landed` on a landed run,
  `--claims` reads `live` and not `landed`, and the verb prints `next: --deploy run`; after the planted
  age `--lease take-over build <slug>` on the second clone succeeds and its walk reaches `deploy.close`.
  Red when: `--landed` writes a terminal status, pin C4.
- **AC10** — When `python deploy_fixture.py --case engine-close` runs `--deploy close` with each of
  `check_unleased`, `check_released` and `check_core_settled` planted false in turn, it exits 3 naming
  that term and writes no transition; with all true it records row T3; a `--close` run in the same
  fixture writes no `deploy.close` transition; a planted red with no filing and a planted filed red not
  yet green each exit 3 naming `check_core_settled`.
  Red when: a build closes past a false term, or the two acts share a name in a message.
- **AC11** — When `python deploy_fixture.py --case engine-red-wait` holds the close on a filed red,
  `python waits.py sweep` wakes it on a planted `core-verdict` ref and re-declares with fewer seconds;
  past the deadline one owner item is raised.
  Red when: a spurious wake restarts the clock, or the wait raises twice.
- **AC12** — When `python supervise.py --check-adapters` and `python record_kinds.py --check` run at the
  pass, each exits 0 with an adapter row for each item S14 names, no `record-door` row serving
  `deploy.record`, and a `comparison` row; `python loop_table.py check --selftest` exits 0 and prints no
  `loop: stand-in` line for any of this unit's six items; and `python supervise.py --fixture --plant adapters`
  shows a rendered argv holding the build's slug in place of `{slug}`.
  Red when: a command item has no adapter, so the supervisor cannot run it, or its argv names no build.
- **AC13** — When `python deploy_fixture.py --case engine-landed-modes` runs `--landed` on a landed run
  under `LANDER_MODE` `primary` and then `in-place`, `--claims` reads the build lease `live` after
  each, and `--settle` of a planted attended hand-off still writes `released`.
  Red when: either arm writes `released` or `landed` at `--landed`, handing the lease over before
  `deploy.unlease`.
- **AC14** — When `python door_fixture.py --case closing-build` runs `--unlease` on its build as the build
  lease's holder, the verb prints `build lease withdrawn` through `run_unlease`, and `grep -c "until
  deploy.unlease lands" unattended.sh` prints 0; `--case closing-build --verb deploy.record` reads held, its
  in-process delete exiting 2 with `not-closing-verb`, and `--verb deploy.unlease` reads held on a deletion;
  and `--unlease` over a planted `landed` tombstone prints `already
  closed` and writes nothing.
  Red when: `--unlease` keeps a body of its own, or `deploy.unlease` is still asserted outside the
  tuple.
- **AC15** — When `python waits_fixture.py --case woken-twice` declares a wait on `refs/gov/core-verdict/`, it
  exits 0; a ref written there wakes it, its recording wake runs and its lease `run/wake/<wait id>` reads
  `landed`; the same key declared again and a second ref written, the next sweep runs the wake a second time
  under `run/wake/<wait id>-2`; and `--on refs/gov/remote/` still exits 2 before any write.
  Red when: the namespace is refused as at `04fefcde5c`, or the second wake never runs, so a red landing's
  close is never asked again.

## 7. Gates

`memory hygiene` · `kit/dogfood doc parity` · `unattended kit gate` · `push-main self-test` · `spec tokens (a spec's own names resolve)` · `lexicon naming predicates` · `kit version markers` · `recall floor` · `recall floor arms` · `python resolver (behaviour + inline parity + idiom ban)` · `driver populations (verbs rowed, free-text verbs driven, conf keys defaulted)` · `scratch-guard self-test` · `tier2-review self-test` · `runtime session-binding fixtures` · `runtime workspace fixtures` · `commit-keys selftest` · `runtime waits fixtures` · `loop transition tables` · `loop transition record` · `record-kinds` · `docs`

New arm: tools/loop/deploy_fixture.py · covers AC1 AC2 AC3 AC4 AC5 AC6 AC7 AC8 AC9 AC10 AC11 AC13 · the worlds `engine-walk`, `engine-records`, `engine-landed` and `engine-close`, which hold every check, the failing case AC6's in `engine-records` staged against `run_unlease` with its copy probe removed · none

New arm: tools/unattended/unattended.test.sh · covers AC9 · the status read after `--landed` on both lander modes, staged against the base driver, which writes `landed` · none

New arm: tools/runtime/supervise.py · covers AC12 · the `adapters` plant, its failing case an argv still holding `{slug}` · none

New arm: tools/runtime/waits_fixture.py · covers AC15 · `woken-twice`, its failing case the wake lease keyed by the wait id alone · none

New arm: tools/memory-tree/door_fixture.py · covers AC14 · the `closing-build` case with `--verb deploy.record` and `--verb deploy.unlease`, staged against a `--unlease` that keeps its own body · none

## 8. Open questions

- **F1 — Where does the `comparison` record live?** Options: (a) a ref keyed by the compared SHA; (b) a
  build-folder record, committed; (c) a field on the landing record. (b) changes the tree it compares,
  and (c) does not exist yet, since a stale comparison never lands. RESOLVED (agent, 2026-10-30,
  delegated): (a), rung 3. widens: none · relaxes: none · grants: PLAY-dClosedLoop-3 the ref namespace
  `refs/gov/comparison/` and the `--deploy` verbs of this unit's items
- **F2 — What grades the records that reach the tree after a landing?** Options: (a) one records-only
  landing through the lander, gated as any landing; (b) a direct push; (c) no tree copy. (b) is a
  bypass and (c) fails TOOL-dWellOiledMachine-58 S5, which needs each copy under the build folder.
  RESOLVED (agent, 2026-10-30, delegated): (a), rung 3, pin C3, scout A's fork 2. widens: none · relaxes: none
- **F3 — Can the transition's folder copy always ride that one landing?** Under `after-release-verifies`
  with `close-only`, on a red landing and under an open review, the close follows `deploy.unlease` by
  days, so no transition exists at that landing. Options: (a) the copy rides the landing when S12's
  `check_close_due` holds, and lands alone otherwise; (b) two landings always; (c) hold the unlease until
  the close, against flow-steps:88-89's "the build stays open after `deploy.unlease`". Pin C3
  states one commit and is true, as one landing, of (a)'s default path alone, so a deviation names the rest. RESOLVED
  (agent, 2026-10-30, delegated): (a), rung 3, deviation 42. widens: none · relaxes: none
- **F4 — Does the lease stay live past `--landed`?** Options: (a) yes, `--landed` writes no status, pin
  C4; (b) TOOL-dPlacedRequest-16 S2's `released`. (b) contradicts cl-dClosedLoop-0508. RESOLVED (agent,
  2026-10-30, delegated): (a), rung 1. The ask for dPlacedRequest, ask row DEPL-dShippedRelease-34, is
  withdrawn: that build is closed and its S2 landed `released` in both arms of
  `tools/unattended/unattended.sh#verb_landed`, so this unit ends those writes itself, S16, its
  criterion the ask's accept line, a fixture run's lease reading `live` after `--landed`, AC13. The
  build run closes ask row DEPL-dShippedRelease-34 when this unit lands. widens: none · relaxes: none
- **F5 — How does `life.unlease` share a body?** TOOL-dWellOiledMachine-58 S9 writes `withdrawn`, exits
  early on a `landed` tombstone with a message that goes stale here, and its acceptance's AC4
  asserts `not-closing-verb` for this name (scout A disagreement 8). Options: (a) move the body to
  `run_unlease --as`, the early exit reading `already closed`; (b) a second body. RESOLVED (agent,
  2026-10-30, delegated): (a), rung 3, `[reuse]`. The ask for dWellOiledMachine, ask row
  DEPL-dShippedRelease-35, is withdrawn: this unit re-expresses TOOL-dWellOiledMachine-58 S9 over
  `run_unlease --as withdrawn` and moves the `deploy.unlease` case of `not-closing-verb` to a name
  still outside the tuple itself, S17, its criterion the ask's accept line, `door_fixture.py` green at
  this unit's landing, AC14. The build run closes ask row DEPL-dShippedRelease-35 when this unit
  lands. widens: none · relaxes: none
- **F6 — In which order do the clause's two acts run?** Clause wording puts tombstones first; S5 of
  TOOL-dWellOiledMachine-58 needs a live lease to prune. Options: (a) mailbox, then tombstone; (b) a
  door exception. (b) widens the door. RESOLVED (agent, 2026-10-30, delegated): (a), rung 1, pin C5,
  deviation 41. widens: none · relaxes: none
- **F7 — How far does "the deploy engine" reach?** Options: (a) the core `deploy.*` items; (b) v1's
  promotion engine as well. v2 split that into two later clauses. RESOLVED (agent, 2026-10-30,
  delegated): (a), rung 1, cl-dClosedLoop-0416 and -0425. widens: none · relaxes: none
- **F8 — What does the walk do with an item that has neither a verb nor a stand-in row?** The table check
  admits a `[[stand-in]]` row only for an item a build transition names, so `item.deploy.recommend` and
  `item.deploy.released` have none, and no verb until units 58 and 5. Options: (a) print `unarmed` naming the
  row's owner and go on; (b) stop the walk; (c) add stand-in rows. (b) holds every close until two later
  units land, and (c) reds `loop_table.py check`. RESOLVED (agent, 2026-12-26, delegated): (a), rung 3,
  flow-steps:105-109's rule for a command with no tool today. widens: none · relaxes: none
- **F9 — How does an adapter's argv name its build?** The supervisor renders three tokens, none a build, and
  the position engine hands a command item no arguments. Options: (a) a `{slug}` token
  `run_command_item` fills from the supervisor's build; (b) the verb reading its session's binding; (c)
  arguments on the engine's answer. (b) reads nothing under a supervisor, which holds no session, and (c)
  widens every reader of that answer. RESOLVED (agent, 2026-12-26, delegated): (a), rung 3. widens: none ·
  relaxes: none
- **F10 — How does a wait on a whole namespace, declared more than once, pass the landed wait kit?**
  `check_on_ref` refuses a whole namespace, and one wait id wakes once in its life, while S13 waits on every
  core verdict and declares one key again. Options: (a) move both bounds in `waits.py`, the first wake's lease
  unchanged; (b) wait on the exact ref of the landed SHA, under a record id carrying a counter; (c) poll on a
  timer. (b) misses the patch build's verdict, which sits at a later SHA, and (c) is a second sweep. RESOLVED
  (agent, 2026-12-26, delegated): (a), rung 3, the seam extended, moved here from DEPL-dShippedRelease-5, whose
  wait is declared later. widens: `check_on_ref` admits a namespace prefix · relaxes: none

## 9. Revision log

- rev-1 · 2026-10-30 · initial draft, from the packet's Items 4, flow-steps:84-90 and :434-446, pins C1,
  C3, C4 and C5, shared interface I10, and scout A's row and disagreements 1, 2, 5, 7, 8, 14 and 15.
- rev-2 · 2026-10-30 · §3 · the Edges gain the mirror of each edge the round-1 spec audit's promoted units declare toward this unit (units 56, 58, 59, 68, 69, 78); no scope, design or criterion moved.
- rev-3 · 2026-11-01 · §3 · the Edges gain the mirror of each edge the round-2 spec audit's promoted units declare toward this unit (units 92, 95, 106); no scope, design or criterion moved.
- rev-4 · 2026-11-01 · §3 · the Edges gain the mirror of each edge the round-3 spec audit's promoted units declare toward this unit (units 108, 123); no scope, design or criterion moved.
- rev-5 · 2026-11-03 · §8 F5 · the citation of TOOL-dWellOiledMachine-58's `not-closing-verb` assertion for `deploy.unlease` moves from a line number, which that spec's rev-5 renumbered onto AC3's `not-holder` line, to its section AC4, by the brief prompts/2026-11-03-prompt-DEPL-dShippedRelease-1-parents-reground.md
- rev-6 · 2026-12-03 · §7 · the leg line gains `driver populations (verbs rowed, free-text verbs driven, conf keys defaulted)`, `scratch-guard self-test` and `tier2-review self-test`, whose guards Files touched's `tools/unattended/unattended.sh` trips, as the spec-token checker named it at 7c685cecc, by the brief 2026-12-03-prompt-DEPL-dShippedRelease-1-spec-tokens-brief; nothing else moved.
- rev-7 · 2026-12-04 · §2 S10, S16, S17 · §3 Edges · §4 Evidence, Files touched · §6 AC13, AC14 · §7 · §8 F4, F5 · the two asks are withdrawn: S16 ends the `released` writes TOOL-dPlacedRequest-16 S2 landed in `#verb_landed`, observed by AC13, and S17 moves TOOL-dWellOiledMachine-58 S9's `--unlease` onto `run_unlease --as withdrawn` with its `not-closing-verb` case, observed by AC14, by the brief 2026-12-04-prompt-DEPL-dShippedRelease-3-askfold-brief and the record 2026-12-04-build-DEPL-dShippedRelease-1-askfold, rows 2, 3.
- rev-8 · 2026-12-26 · §2 S1, S4 to S8, S10, S11, S13 to S15, S17, §3, §4, §6 AC1, AC6, AC10, AC12 and AC14, §7, §8 F8 and F9, §10 · re-grounded on HEAD `04fefcde5c`: the needs order, the item rows and the closer are cited as landed (`derive_needs_order`, `run_unlease_verb`), the owner gate is read by `read_held_gates` because `check_owner_disposition` landed as another question, the close move is row T3 on the outcome `closed` and `release-outcome` joins the transition fields, two of the six items hold a stand-in row and two later items hold neither row nor verb (F8), an adapter argv gains its build (F9) and the `record-door` row gives way, a wake is a function of `waits.py`, the records landing takes the landing ticket, the kind row takes the `purpose` the registry requires, and line citations become symbols, by the brief 2026-12-26-prompt-DEPL-dShippedRelease-1-reground-brief. Correction pass, the same day, §2 S13 and new S18, §3 Edges, §4, §6 new AC15, §7, §8 F10: the two bounds of `waits.py` this unit's own wait needs are built here, at order 10, and no longer at DEPL-dShippedRelease-5's order 15.
- rev-9 · 2026-12-27 · §2 S1, S5 to S13, S15, S17, §3, §4 "The one commit", Inventory, Rollout and Files touched, §5 security and risks, §6 lead and AC8, §7, §8 F2 and F3 · the built unit's deviation records folded, each checked against the pass commit `ad23698c82`: 2026-12-27-build-DEPL-dShippedRelease-4-deviation-874 (a records landing sends no notice), 2026-12-27-build-DEPL-dShippedRelease-4-deviation-875 (the driver gains `--deploy parents`), 2026-12-27-build-DEPL-dShippedRelease-4-deviation-876 (a message that has its copy gets no second one), 2026-12-27-build-DEPL-dShippedRelease-4-deviation-877 (a build whose lease is over posts no notice), 2026-12-27-build-DEPL-dShippedRelease-4-deviation-878 (a mail ref of owner items alone keeps no mailbox open), 2026-12-27-build-DEPL-dShippedRelease-4-deviation-879 (under `--as landed` the unit leases end after the prunes), 2026-12-27-build-DEPL-dShippedRelease-4-deviation-880 (one records landing, one commit per writer, so §4's text, S12, F2 and F3 say landing where they said commit, the heading of §4 kept because other specs cite it), 2026-12-27-build-DEPL-dShippedRelease-4-deviation-881 (with leases off the walk before a landing still asks its items), 2026-12-27-build-DEPL-dShippedRelease-4-deviation-882 (a lease already over is answered before the writer check), 2026-12-27-build-DEPL-dShippedRelease-4-deviation-883 (the `next:` line names the landed commit), 2026-12-27-build-DEPL-dShippedRelease-4-deviation-884 (a wait the owner holds is not declared again), 2026-12-27-build-DEPL-dShippedRelease-4-deviation-885 (a replayed claim prints `yield` and a new one is refused `tombstone`, in AC8 and S9) and 2026-12-27-build-DEPL-dShippedRelease-4-deviation-886 (the named cases run in the worlds `CASE_NAMES` maps them to); the records of the design were carried already and moved no text for themselves: 2026-10-30-build-DEPL-dShippedRelease-4-deviation-41 at S8 and F6, 2026-10-30-build-DEPL-dShippedRelease-4-deviation-42 at §4 and F3, 2026-11-03-build-DEPL-dShippedRelease-4-deviation-43 at F5; no status, label or number moved.

## 10. Reuse audit

The seams extended are the landed closer, `tools/unattended/unattended.sh#run_unlease_verb` (moved to
`run_unlease`), `#verb_landed`, `#check_authorization`, `#read_held_gates` and `#write_close_commit`'s
commit shape there, `tools/loop/loop_lib.py#derive_needs_order` for the order and
`tools/runtime/supervise.py#run_command_item` for the adapters. The scout's record,
`2026-10-30-build-DEPL-dShippedRelease-1-reuse-scout-a.md`, names the closer as the one to extend, and no
existing seam walks a step's items. Scout A's row holds, with one correction: both of `verb_landed`'s status
writes read `released` since TOOL-dPlacedRequest-16 landed. The recall probe's hits were this build's scout record and
TOOL-dPlacedRequest-16's scout; neither disagreed with source.

Recall terms used: `python tools/memory-recall/query.py "how is a build's lease closed after landing and what happens to its mailbox" --terms "tombstone lease unlease mailbox prune closing verbs landed terminal status take-over claim"`
