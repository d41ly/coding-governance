# TOOL-dLinkedLibrary-1 — decisions split by kind: reuse entries as level-3 units, the major-decision log, its rows routed by two raters, and the `[records]` rule reworded

**Status:** CLOSED · rev-8 · 2026-12-06 · node d · Tier-2 · base 5fede642 · streams tooling · order 8 · advances TOOL-dLinkedLibrary-26

**Carries:** cl-dClosedLoop-0238@b2c1827b whole
**Carries:** node:policy-key.decisions.major
**Carries:** node:policy-key.reuse.propose
**Carries:** node:record-kind.decision

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-10-26-build-TOOL-dLinkedLibrary-1-agent-ledger.md](../build/2026-10-26-build-TOOL-dLinkedLibrary-1-agent-ledger.md) | log | TOOL-dLinkedLibrary-2 TOOL-dLinkedLibrary-3 TOOL-dLinkedLibrary-4 TOOL-dLinkedLibrary-5 TOOL-dLinkedLibrary-6 TOOL-dLinkedLibrary-7 TOOL-dLinkedLibrary-8 TOOL-dLinkedLibrary-9 TOOL-dLinkedLibrary-10 TOOL-dLinkedLibrary-11 TOOL-dLinkedLibrary-12 TOOL-dLinkedLibrary-13 TOOL-dLinkedLibrary-14 TOOL-dLinkedLibrary-15 TOOL-dLinkedLibrary-16 TOOL-dLinkedLibrary-17 TOOL-dLinkedLibrary-18 TOOL-dLinkedLibrary-19 TOOL-dLinkedLibrary-20 TOOL-dLinkedLibrary-21 TOOL-dLinkedLibrary-22 TOOL-dLinkedLibrary-23 TOOL-dLinkedLibrary-24 TOOL-dLinkedLibrary-25 TOOL-dLinkedLibrary-37 TOOL-dLinkedLibrary-38 TOOL-dLinkedLibrary-39 TOOL-dLinkedLibrary-40 TOOL-dLinkedLibrary-41 TOOL-dLinkedLibrary-42 TOOL-dLinkedLibrary-43 TOOL-dLinkedLibrary-44 TOOL-dLinkedLibrary-45 TOOL-dLinkedLibrary-46 TOOL-dLinkedLibrary-47 TOOL-dLinkedLibrary-48 TOOL-dLinkedLibrary-49 TOOL-dLinkedLibrary-50 TOOL-dLinkedLibrary-51 TOOL-dLinkedLibrary-52 TOOL-dLinkedLibrary-53 TOOL-dLinkedLibrary-54 TOOL-dLinkedLibrary-55 TOOL-dLinkedLibrary-56 TOOL-dLinkedLibrary-57 TOOL-dLinkedLibrary-58 TOOL-dLinkedLibrary-59 TOOL-dLinkedLibrary-60 TOOL-dLinkedLibrary-61 TOOL-dLinkedLibrary-62 TOOL-dLinkedLibrary-63 TOOL-dLinkedLibrary-64 TOOL-dLinkedLibrary-65 TOOL-dLinkedLibrary-66 TOOL-dLinkedLibrary-67 TOOL-dLinkedLibrary-68 TOOL-dLinkedLibrary-69 TOOL-dLinkedLibrary-70 TOOL-dLinkedLibrary-71 TOOL-dLinkedLibrary-72 TOOL-dLinkedLibrary-73 TOOL-dLinkedLibrary-74 TOOL-dLinkedLibrary-75 TOOL-dLinkedLibrary-76 TOOL-dLinkedLibrary-77 TOOL-dLinkedLibrary-78 TOOL-dLinkedLibrary-79 TOOL-dLinkedLibrary-80 TOOL-dLinkedLibrary-81 TOOL-dLinkedLibrary-82 TOOL-dLinkedLibrary-83 TOOL-dLinkedLibrary-84 TOOL-dLinkedLibrary-85 TOOL-dLinkedLibrary-86 TOOL-dLinkedLibrary-87 TOOL-dLinkedLibrary-88 TOOL-dLinkedLibrary-89 TOOL-dLinkedLibrary-90 TOOL-dLinkedLibrary-91 TOOL-dLinkedLibrary-92 TOOL-dLinkedLibrary-93 TOOL-dLinkedLibrary-94 TOOL-dLinkedLibrary-95 TOOL-dLinkedLibrary-96 TOOL-dLinkedLibrary-97 TOOL-dLinkedLibrary-98 TOOL-dLinkedLibrary-99 TOOL-dLinkedLibrary-100 TOOL-dLinkedLibrary-101 TOOL-dLinkedLibrary-102 |
| [2026-10-26-build-TOOL-dLinkedLibrary-1-deviation-11.md](../build/2026-10-26-build-TOOL-dLinkedLibrary-1-deviation-11.md) | deviation | — |
| [2026-10-26-build-TOOL-dLinkedLibrary-1-fix-return.md](../build/2026-10-26-build-TOOL-dLinkedLibrary-1-fix-return.md) | research | TOOL-dLinkedLibrary-4 TOOL-dLinkedLibrary-6 TOOL-dLinkedLibrary-7 TOOL-dLinkedLibrary-11 TOOL-dLinkedLibrary-12 TOOL-dLinkedLibrary-16 TOOL-dLinkedLibrary-19 TOOL-dLinkedLibrary-23 |
| [2026-10-26-build-TOOL-dLinkedLibrary-1-reuse-scout-a.md](../build/2026-10-26-build-TOOL-dLinkedLibrary-1-reuse-scout-a.md) | research | TOOL-dLinkedLibrary-2 TOOL-dLinkedLibrary-3 TOOL-dLinkedLibrary-5 TOOL-dLinkedLibrary-6 TOOL-dLinkedLibrary-13 TOOL-dLinkedLibrary-22 TOOL-dLinkedLibrary-24 TOOL-dLinkedLibrary-25 |
| [2026-10-26-build-TOOL-dLinkedLibrary-1-reuse-scout-b.md](../build/2026-10-26-build-TOOL-dLinkedLibrary-1-reuse-scout-b.md) | research | TOOL-dLinkedLibrary-4 TOOL-dLinkedLibrary-7 TOOL-dLinkedLibrary-11 TOOL-dLinkedLibrary-12 TOOL-dLinkedLibrary-17 TOOL-dLinkedLibrary-18 |
| [2026-10-26-build-TOOL-dLinkedLibrary-1-reuse-scout-c.md](../build/2026-10-26-build-TOOL-dLinkedLibrary-1-reuse-scout-c.md) | research | TOOL-dLinkedLibrary-14 TOOL-dLinkedLibrary-15 TOOL-dLinkedLibrary-16 TOOL-dLinkedLibrary-19 TOOL-dLinkedLibrary-20 TOOL-dLinkedLibrary-21 |
| [2026-10-26-build-TOOL-dLinkedLibrary-1-reuse-scout-d.md](../build/2026-10-26-build-TOOL-dLinkedLibrary-1-reuse-scout-d.md) | research | TOOL-dLinkedLibrary-8 TOOL-dLinkedLibrary-9 TOOL-dLinkedLibrary-10 TOOL-dLinkedLibrary-23 |
| [2026-10-26-build-TOOL-dLinkedLibrary-1-spec-stage-returns.md](../build/2026-10-26-build-TOOL-dLinkedLibrary-1-spec-stage-returns.md) | research | TOOL-dLinkedLibrary-2 TOOL-dLinkedLibrary-3 TOOL-dLinkedLibrary-4 TOOL-dLinkedLibrary-5 TOOL-dLinkedLibrary-6 TOOL-dLinkedLibrary-7 TOOL-dLinkedLibrary-8 TOOL-dLinkedLibrary-9 TOOL-dLinkedLibrary-10 TOOL-dLinkedLibrary-11 TOOL-dLinkedLibrary-12 TOOL-dLinkedLibrary-13 TOOL-dLinkedLibrary-14 TOOL-dLinkedLibrary-15 TOOL-dLinkedLibrary-16 TOOL-dLinkedLibrary-17 TOOL-dLinkedLibrary-18 TOOL-dLinkedLibrary-19 TOOL-dLinkedLibrary-20 TOOL-dLinkedLibrary-21 TOOL-dLinkedLibrary-22 TOOL-dLinkedLibrary-23 TOOL-dLinkedLibrary-24 TOOL-dLinkedLibrary-25 |
| [2026-10-27-build-TOOL-dLinkedLibrary-1-departures-spec.md](../build/2026-10-27-build-TOOL-dLinkedLibrary-1-departures-spec.md) | journal | — |
| [2026-10-27-build-TOOL-dLinkedLibrary-1-deviation-12.md](../build/2026-10-27-build-TOOL-dLinkedLibrary-1-deviation-12.md) | deviation | — |
| [2026-10-28-build-TOOL-dLinkedLibrary-1-crosscheck-returns.md](../build/2026-10-28-build-TOOL-dLinkedLibrary-1-crosscheck-returns.md) | research | — |
| [2026-10-28-build-TOOL-dLinkedLibrary-1-deviation-13.md](../build/2026-10-28-build-TOOL-dLinkedLibrary-1-deviation-13.md) | deviation | — |
| [2026-10-28-build-TOOL-dLinkedLibrary-1-parents-crosscheck.md](../build/2026-10-28-build-TOOL-dLinkedLibrary-1-parents-crosscheck.md) | research | — |
| [2026-10-28-build-TOOL-dLinkedLibrary-1-reground-returns.md](../build/2026-10-28-build-TOOL-dLinkedLibrary-1-reground-returns.md) | research | — |
| [2026-11-05-build-TOOL-dLinkedLibrary-1-crosscheck-returns.md](../build/2026-11-05-build-TOOL-dLinkedLibrary-1-crosscheck-returns.md) | research | TOOL-dLinkedLibrary-8 TOOL-dLinkedLibrary-13 TOOL-dLinkedLibrary-22 |
| [2026-11-05-build-TOOL-dLinkedLibrary-1-deviation-14.md](../build/2026-11-05-build-TOOL-dLinkedLibrary-1-deviation-14.md) | deviation | — |
| [2026-11-05-build-TOOL-dLinkedLibrary-1-parents-crosscheck.md](../build/2026-11-05-build-TOOL-dLinkedLibrary-1-parents-crosscheck.md) | research | TOOL-dLinkedLibrary-8 TOOL-dLinkedLibrary-13 TOOL-dLinkedLibrary-22 |
| [2026-11-05-build-TOOL-dLinkedLibrary-1-reground-returns.md](../build/2026-11-05-build-TOOL-dLinkedLibrary-1-reground-returns.md) | research | TOOL-dLinkedLibrary-8 TOOL-dLinkedLibrary-13 TOOL-dLinkedLibrary-22 |
| [2026-12-03-build-TOOL-dLinkedLibrary-1-asbuilt-crosscheck.md](../build/2026-12-03-build-TOOL-dLinkedLibrary-1-asbuilt-crosscheck.md) | research | — |
| [2026-12-04-build-TOOL-dLinkedLibrary-1-askfold.md](../build/2026-12-04-build-TOOL-dLinkedLibrary-1-askfold.md) | research | — |
| [2026-12-05-build-TOOL-dLinkedLibrary-1-acceptance-ledger.md](../build/2026-12-05-build-TOOL-dLinkedLibrary-1-acceptance-ledger.md) | journal | — |
| [2026-12-06-build-TOOL-dLinkedLibrary-1-decision-labels-a.md](../build/2026-12-06-build-TOOL-dLinkedLibrary-1-decision-labels-a.md) | journal | — |
| [2026-12-06-build-TOOL-dLinkedLibrary-1-decision-labels-a2.md](../build/2026-12-06-build-TOOL-dLinkedLibrary-1-decision-labels-a2.md) | journal | — |
| [2026-12-06-build-TOOL-dLinkedLibrary-1-decision-labels-a3.md](../build/2026-12-06-build-TOOL-dLinkedLibrary-1-decision-labels-a3.md) | journal | — |
| [2026-12-06-build-TOOL-dLinkedLibrary-1-decision-labels-a4.md](../build/2026-12-06-build-TOOL-dLinkedLibrary-1-decision-labels-a4.md) | journal | — |
| [2026-12-06-build-TOOL-dLinkedLibrary-1-decision-labels-b.md](../build/2026-12-06-build-TOOL-dLinkedLibrary-1-decision-labels-b.md) | journal | — |
| [2026-12-06-build-TOOL-dLinkedLibrary-1-decision-labels-b2.md](../build/2026-12-06-build-TOOL-dLinkedLibrary-1-decision-labels-b2.md) | journal | — |
| [2026-12-06-build-TOOL-dLinkedLibrary-1-decision-labels-b3.md](../build/2026-12-06-build-TOOL-dLinkedLibrary-1-decision-labels-b3.md) | journal | — |
| [2026-12-06-build-TOOL-dLinkedLibrary-1-decision-labels-b4.md](../build/2026-12-06-build-TOOL-dLinkedLibrary-1-decision-labels-b4.md) | journal | — |
| [2026-12-06-build-TOOL-dLinkedLibrary-1-decision-routing.md](../build/2026-12-06-build-TOOL-dLinkedLibrary-1-decision-routing.md) | log | — |
| [2026-12-06-build-TOOL-dLinkedLibrary-1-red-fix-9.md](../build/2026-12-06-build-TOOL-dLinkedLibrary-1-red-fix-9.md) | red-fix | — |
| [2026-12-08-build-TOOL-dLinkedLibrary-1-override-1.md](../build/2026-12-08-build-TOOL-dLinkedLibrary-1-override-1.md) | override | — |
| [2026-12-14-build-TOOL-dLinkedLibrary-1-seen-red-ledger.md](../build/2026-12-14-build-TOOL-dLinkedLibrary-1-seen-red-ledger.md) | journal | — |
| [2026-12-15-build-TOOL-dLinkedLibrary-1-flake-1.md](../build/2026-12-15-build-TOOL-dLinkedLibrary-1-flake-1.md) | flake | — |
| [2026-12-15-build-TOOL-dLinkedLibrary-1-leg-tail-1.md](../build/2026-12-15-build-TOOL-dLinkedLibrary-1-leg-tail-1.md) | leg-tail | — |
| [2026-12-15-build-TOOL-dLinkedLibrary-1-leg-tail-2.md](../build/2026-12-15-build-TOOL-dLinkedLibrary-1-leg-tail-2.md) | leg-tail | — |
| [2026-12-15-build-TOOL-dLinkedLibrary-1-leg-tail-3.md](../build/2026-12-15-build-TOOL-dLinkedLibrary-1-leg-tail-3.md) | leg-tail | — |
| [2026-12-15-build-TOOL-dLinkedLibrary-1-leg-tail-4.md](../build/2026-12-15-build-TOOL-dLinkedLibrary-1-leg-tail-4.md) | leg-tail | — |
| [2026-12-15-build-TOOL-dLinkedLibrary-1-leg-tail-5.md](../build/2026-12-15-build-TOOL-dLinkedLibrary-1-leg-tail-5.md) | leg-tail | — |
| [2026-12-15-build-TOOL-dLinkedLibrary-1-red-fix-32.md](../build/2026-12-15-build-TOOL-dLinkedLibrary-1-red-fix-32.md) | red-fix | — |
| [2026-12-15-build-TOOL-dLinkedLibrary-1-red-fix-36.md](../build/2026-12-15-build-TOOL-dLinkedLibrary-1-red-fix-36.md) | red-fix | — |
| [2026-12-15-build-TOOL-dLinkedLibrary-1-red-fix-37.md](../build/2026-12-15-build-TOOL-dLinkedLibrary-1-red-fix-37.md) | red-fix | — |
| [2026-12-15-build-TOOL-dLinkedLibrary-1-red-fix-44.md](../build/2026-12-15-build-TOOL-dLinkedLibrary-1-red-fix-44.md) | red-fix | — |
| [2026-12-15-build-TOOL-dLinkedLibrary-1-red-fix-46.md](../build/2026-12-15-build-TOOL-dLinkedLibrary-1-red-fix-46.md) | red-fix | — |
| [2026-12-15-build-TOOL-dLinkedLibrary-1-red-fix-56.md](../build/2026-12-15-build-TOOL-dLinkedLibrary-1-red-fix-56.md) | red-fix | — |
| [2026-12-15-build-TOOL-dLinkedLibrary-1-red-fix-57.md](../build/2026-12-15-build-TOOL-dLinkedLibrary-1-red-fix-57.md) | red-fix | — |
| [2026-12-15-build-TOOL-dLinkedLibrary-1-red-fix-61.md](../build/2026-12-15-build-TOOL-dLinkedLibrary-1-red-fix-61.md) | red-fix | — |
| [2026-12-15-build-TOOL-dLinkedLibrary-1-red-fix-62.md](../build/2026-12-15-build-TOOL-dLinkedLibrary-1-red-fix-62.md) | red-fix | — |
| [2026-12-15-build-TOOL-dLinkedLibrary-1-red-fix-63.md](../build/2026-12-15-build-TOOL-dLinkedLibrary-1-red-fix-63.md) | red-fix | — |
| [2026-12-15-build-TOOL-dLinkedLibrary-1-red-fix-64.md](../build/2026-12-15-build-TOOL-dLinkedLibrary-1-red-fix-64.md) | red-fix | — |
| [2026-12-15-build-TOOL-dLinkedLibrary-1-red-fix-65.md](../build/2026-12-15-build-TOOL-dLinkedLibrary-1-red-fix-65.md) | red-fix | — |
| [2026-12-15-build-TOOL-dLinkedLibrary-1-red-fix-72.md](../build/2026-12-15-build-TOOL-dLinkedLibrary-1-red-fix-72.md) | red-fix | — |
| [2026-12-15-build-TOOL-dLinkedLibrary-1-red-fix-73.md](../build/2026-12-15-build-TOOL-dLinkedLibrary-1-red-fix-73.md) | red-fix | — |
| [2026-12-15-build-TOOL-dLinkedLibrary-1-red-fix-74.md](../build/2026-12-15-build-TOOL-dLinkedLibrary-1-red-fix-74.md) | red-fix | — |
| [2026-12-15-build-TOOL-dLinkedLibrary-1-red-fix-75.md](../build/2026-12-15-build-TOOL-dLinkedLibrary-1-red-fix-75.md) | red-fix | — |
| [2026-12-15-build-TOOL-dLinkedLibrary-1-red-fix-76.md](../build/2026-12-15-build-TOOL-dLinkedLibrary-1-red-fix-76.md) | red-fix | — |
| [2026-12-15-build-TOOL-dLinkedLibrary-1-red-fix-77.md](../build/2026-12-15-build-TOOL-dLinkedLibrary-1-red-fix-77.md) | red-fix | — |
| [2026-12-15-build-TOOL-dLinkedLibrary-1-red-fix-78.md](../build/2026-12-15-build-TOOL-dLinkedLibrary-1-red-fix-78.md) | red-fix | — |
| [2026-12-15-build-TOOL-dLinkedLibrary-1-red-fix-79.md](../build/2026-12-15-build-TOOL-dLinkedLibrary-1-red-fix-79.md) | red-fix | — |
| [2026-12-15-build-TOOL-dLinkedLibrary-1-red-fix-80.md](../build/2026-12-15-build-TOOL-dLinkedLibrary-1-red-fix-80.md) | red-fix | — |
| [2026-12-15-build-TOOL-dLinkedLibrary-1-red-fix-81.md](../build/2026-12-15-build-TOOL-dLinkedLibrary-1-red-fix-81.md) | red-fix | — |
| [2026-12-15-build-TOOL-dLinkedLibrary-1-red-fix-82.md](../build/2026-12-15-build-TOOL-dLinkedLibrary-1-red-fix-82.md) | red-fix | — |
| [2026-12-15-build-TOOL-dLinkedLibrary-1-red-fix-83.md](../build/2026-12-15-build-TOOL-dLinkedLibrary-1-red-fix-83.md) | red-fix | — |
| [2026-12-15-build-TOOL-dLinkedLibrary-1-red-fix-84.md](../build/2026-12-15-build-TOOL-dLinkedLibrary-1-red-fix-84.md) | red-fix | — |
| [2026-12-15-build-TOOL-dLinkedLibrary-1-widen-27.md](../build/2026-12-15-build-TOOL-dLinkedLibrary-1-widen-27.md) | widen | — |
| [2026-12-15-build-TOOL-dLinkedLibrary-1-widen-28.md](../build/2026-12-15-build-TOOL-dLinkedLibrary-1-widen-28.md) | widen | — |
| [2026-12-15-build-TOOL-dLinkedLibrary-1-widen-29.md](../build/2026-12-15-build-TOOL-dLinkedLibrary-1-widen-29.md) | widen | — |
| [2026-12-15-build-TOOL-dLinkedLibrary-1-widen-30.md](../build/2026-12-15-build-TOOL-dLinkedLibrary-1-widen-30.md) | widen | — |
| [2026-12-15-build-TOOL-dLinkedLibrary-1-widen-34.md](../build/2026-12-15-build-TOOL-dLinkedLibrary-1-widen-34.md) | widen | — |
| [2026-12-15-build-TOOL-dLinkedLibrary-1-widen-36.md](../build/2026-12-15-build-TOOL-dLinkedLibrary-1-widen-36.md) | widen | — |
| [2026-12-15-build-TOOL-dLinkedLibrary-1-widen-37.md](../build/2026-12-15-build-TOOL-dLinkedLibrary-1-widen-37.md) | widen | — |
| [2026-12-15-build-TOOL-dLinkedLibrary-1-widen-38.md](../build/2026-12-15-build-TOOL-dLinkedLibrary-1-widen-38.md) | widen | — |
| [2026-12-15-build-TOOL-dLinkedLibrary-1-widen-40.md](../build/2026-12-15-build-TOOL-dLinkedLibrary-1-widen-40.md) | widen | — |
| [2026-12-15-build-TOOL-dLinkedLibrary-1-widen-41.md](../build/2026-12-15-build-TOOL-dLinkedLibrary-1-widen-41.md) | widen | — |
| [2026-12-16-build-TOOL-dLinkedLibrary-1-flake-2.md](../build/2026-12-16-build-TOOL-dLinkedLibrary-1-flake-2.md) | flake | — |
| [2026-12-16-build-TOOL-dLinkedLibrary-1-flake-3.md](../build/2026-12-16-build-TOOL-dLinkedLibrary-1-flake-3.md) | flake | — |
| [2026-12-16-build-TOOL-dLinkedLibrary-1-flake-4.md](../build/2026-12-16-build-TOOL-dLinkedLibrary-1-flake-4.md) | flake | — |
| [2026-12-16-build-TOOL-dLinkedLibrary-1-flake-5.md](../build/2026-12-16-build-TOOL-dLinkedLibrary-1-flake-5.md) | flake | — |
| [2026-12-16-build-TOOL-dLinkedLibrary-1-leg-tail-10.md](../build/2026-12-16-build-TOOL-dLinkedLibrary-1-leg-tail-10.md) | leg-tail | — |
| [2026-12-16-build-TOOL-dLinkedLibrary-1-leg-tail-11.md](../build/2026-12-16-build-TOOL-dLinkedLibrary-1-leg-tail-11.md) | leg-tail | — |
| [2026-12-16-build-TOOL-dLinkedLibrary-1-leg-tail-12.md](../build/2026-12-16-build-TOOL-dLinkedLibrary-1-leg-tail-12.md) | leg-tail | — |
| [2026-12-16-build-TOOL-dLinkedLibrary-1-leg-tail-13.md](../build/2026-12-16-build-TOOL-dLinkedLibrary-1-leg-tail-13.md) | leg-tail | — |
| [2026-12-16-build-TOOL-dLinkedLibrary-1-leg-tail-14.md](../build/2026-12-16-build-TOOL-dLinkedLibrary-1-leg-tail-14.md) | leg-tail | — |
| [2026-12-16-build-TOOL-dLinkedLibrary-1-leg-tail-15.md](../build/2026-12-16-build-TOOL-dLinkedLibrary-1-leg-tail-15.md) | leg-tail | — |
| [2026-12-16-build-TOOL-dLinkedLibrary-1-leg-tail-16.md](../build/2026-12-16-build-TOOL-dLinkedLibrary-1-leg-tail-16.md) | leg-tail | — |
| [2026-12-16-build-TOOL-dLinkedLibrary-1-leg-tail-6.md](../build/2026-12-16-build-TOOL-dLinkedLibrary-1-leg-tail-6.md) | leg-tail | — |
| [2026-12-16-build-TOOL-dLinkedLibrary-1-leg-tail-7.md](../build/2026-12-16-build-TOOL-dLinkedLibrary-1-leg-tail-7.md) | leg-tail | — |
| [2026-12-16-build-TOOL-dLinkedLibrary-1-leg-tail-8.md](../build/2026-12-16-build-TOOL-dLinkedLibrary-1-leg-tail-8.md) | leg-tail | — |
| [2026-12-16-build-TOOL-dLinkedLibrary-1-leg-tail-9.md](../build/2026-12-16-build-TOOL-dLinkedLibrary-1-leg-tail-9.md) | leg-tail | — |
| [2026-12-16-build-TOOL-dLinkedLibrary-1-red-fix-85.md](../build/2026-12-16-build-TOOL-dLinkedLibrary-1-red-fix-85.md) | red-fix | — |
| [2026-12-16-build-TOOL-dLinkedLibrary-1-red-fix-86.md](../build/2026-12-16-build-TOOL-dLinkedLibrary-1-red-fix-86.md) | red-fix | — |
| [2026-12-16-build-TOOL-dLinkedLibrary-1-red-fix-87.md](../build/2026-12-16-build-TOOL-dLinkedLibrary-1-red-fix-87.md) | red-fix | — |
| [2026-12-16-build-TOOL-dLinkedLibrary-1-red-fix-88.md](../build/2026-12-16-build-TOOL-dLinkedLibrary-1-red-fix-88.md) | red-fix | — |
| [2026-12-16-build-TOOL-dLinkedLibrary-1-red-fix-89.md](../build/2026-12-16-build-TOOL-dLinkedLibrary-1-red-fix-89.md) | red-fix | — |
| [2026-12-16-build-TOOL-dLinkedLibrary-1-red-fix-90.md](../build/2026-12-16-build-TOOL-dLinkedLibrary-1-red-fix-90.md) | red-fix | — |
| [2026-12-16-build-TOOL-dLinkedLibrary-1-red-fix-91.md](../build/2026-12-16-build-TOOL-dLinkedLibrary-1-red-fix-91.md) | red-fix | — |
| [2026-12-16-build-TOOL-dLinkedLibrary-1-red-fix-92.md](../build/2026-12-16-build-TOOL-dLinkedLibrary-1-red-fix-92.md) | red-fix | — |
| [2026-12-16-build-TOOL-dLinkedLibrary-1-red-fix-93.md](../build/2026-12-16-build-TOOL-dLinkedLibrary-1-red-fix-93.md) | red-fix | — |
| [2026-12-16-build-TOOL-dLinkedLibrary-1-red-fix-94.md](../build/2026-12-16-build-TOOL-dLinkedLibrary-1-red-fix-94.md) | red-fix | — |
| [2026-12-16-build-TOOL-dLinkedLibrary-1-runlog-84129256.md](../build/2026-12-16-build-TOOL-dLinkedLibrary-1-runlog-84129256.md) | log | TOOL-dLinkedLibrary-2 TOOL-dLinkedLibrary-3 TOOL-dLinkedLibrary-4 TOOL-dLinkedLibrary-5 TOOL-dLinkedLibrary-6 TOOL-dLinkedLibrary-7 TOOL-dLinkedLibrary-8 TOOL-dLinkedLibrary-9 TOOL-dLinkedLibrary-10 TOOL-dLinkedLibrary-11 TOOL-dLinkedLibrary-12 TOOL-dLinkedLibrary-13 TOOL-dLinkedLibrary-14 TOOL-dLinkedLibrary-15 TOOL-dLinkedLibrary-16 TOOL-dLinkedLibrary-17 TOOL-dLinkedLibrary-18 TOOL-dLinkedLibrary-19 TOOL-dLinkedLibrary-20 TOOL-dLinkedLibrary-21 TOOL-dLinkedLibrary-22 TOOL-dLinkedLibrary-23 TOOL-dLinkedLibrary-24 TOOL-dLinkedLibrary-25 TOOL-dLinkedLibrary-37 TOOL-dLinkedLibrary-38 TOOL-dLinkedLibrary-39 TOOL-dLinkedLibrary-42 TOOL-dLinkedLibrary-43 TOOL-dLinkedLibrary-44 TOOL-dLinkedLibrary-45 TOOL-dLinkedLibrary-46 TOOL-dLinkedLibrary-47 TOOL-dLinkedLibrary-48 TOOL-dLinkedLibrary-49 TOOL-dLinkedLibrary-50 TOOL-dLinkedLibrary-51 TOOL-dLinkedLibrary-52 TOOL-dLinkedLibrary-53 TOOL-dLinkedLibrary-55 TOOL-dLinkedLibrary-60 TOOL-dLinkedLibrary-61 TOOL-dLinkedLibrary-62 TOOL-dLinkedLibrary-63 TOOL-dLinkedLibrary-64 TOOL-dLinkedLibrary-65 TOOL-dLinkedLibrary-67 TOOL-dLinkedLibrary-69 TOOL-dLinkedLibrary-70 TOOL-dLinkedLibrary-71 TOOL-dLinkedLibrary-72 TOOL-dLinkedLibrary-73 TOOL-dLinkedLibrary-74 TOOL-dLinkedLibrary-76 TOOL-dLinkedLibrary-77 TOOL-dLinkedLibrary-78 TOOL-dLinkedLibrary-79 TOOL-dLinkedLibrary-80 TOOL-dLinkedLibrary-81 TOOL-dLinkedLibrary-82 TOOL-dLinkedLibrary-83 TOOL-dLinkedLibrary-84 TOOL-dLinkedLibrary-85 TOOL-dLinkedLibrary-86 TOOL-dLinkedLibrary-87 TOOL-dLinkedLibrary-88 TOOL-dLinkedLibrary-89 TOOL-dLinkedLibrary-90 TOOL-dLinkedLibrary-91 TOOL-dLinkedLibrary-93 TOOL-dLinkedLibrary-94 TOOL-dLinkedLibrary-95 TOOL-dLinkedLibrary-96 TOOL-dLinkedLibrary-102 TOOL-dLinkedLibrary-105 TOOL-dLinkedLibrary-106 TOOL-dLinkedLibrary-107 TOOL-dLinkedLibrary-112 TOOL-dLinkedLibrary-113 TOOL-dLinkedLibrary-114 TOOL-dLinkedLibrary-115 TOOL-dLinkedLibrary-116 TOOL-dLinkedLibrary-117 |
| [2026-12-16-build-TOOL-dLinkedLibrary-1-widen-45.md](../build/2026-12-16-build-TOOL-dLinkedLibrary-1-widen-45.md) | widen | — |
| [2026-12-16-build-TOOL-dLinkedLibrary-1-widen-46.md](../build/2026-12-16-build-TOOL-dLinkedLibrary-1-widen-46.md) | widen | — |
| [2026-12-17-build-TOOL-dLinkedLibrary-1-override-2.md](../build/2026-12-17-build-TOOL-dLinkedLibrary-1-override-2.md) | override | — |
| [2026-12-17-build-TOOL-dLinkedLibrary-1-red-fix-95.md](../build/2026-12-17-build-TOOL-dLinkedLibrary-1-red-fix-95.md) | red-fix | — |
| [2026-12-18-build-TOOL-dLinkedLibrary-1-override-4.md](../build/2026-12-18-build-TOOL-dLinkedLibrary-1-override-4.md) | override | — |
| [2026-12-18-build-TOOL-dLinkedLibrary-1-red-fix-96.md](../build/2026-12-18-build-TOOL-dLinkedLibrary-1-red-fix-96.md) | red-fix | — |
| [2026-12-18-build-TOOL-dLinkedLibrary-1-red-fix-97.md](../build/2026-12-18-build-TOOL-dLinkedLibrary-1-red-fix-97.md) | red-fix | — |
| [2026-12-18-build-TOOL-dLinkedLibrary-1-red-fix-98.md](../build/2026-12-18-build-TOOL-dLinkedLibrary-1-red-fix-98.md) | red-fix | — |
| [2026-12-18-build-TOOL-dLinkedLibrary-1-red-fix-99.md](../build/2026-12-18-build-TOOL-dLinkedLibrary-1-red-fix-99.md) | red-fix | — |
| [2026-10-26-prompt-TOOL-dLinkedLibrary-1-1-reuse-scout.md](../prompts/2026-10-26-prompt-TOOL-dLinkedLibrary-1-1-reuse-scout.md) | journal | — |
| [2026-10-26-prompt-TOOL-dLinkedLibrary-1-2-reuse-scout.md](../prompts/2026-10-26-prompt-TOOL-dLinkedLibrary-1-2-reuse-scout.md) | journal | — |
| [2026-10-26-prompt-TOOL-dLinkedLibrary-1-3-reuse-scout.md](../prompts/2026-10-26-prompt-TOOL-dLinkedLibrary-1-3-reuse-scout.md) | journal | — |
| [2026-10-26-prompt-TOOL-dLinkedLibrary-1-4-reuse-scout.md](../prompts/2026-10-26-prompt-TOOL-dLinkedLibrary-1-4-reuse-scout.md) | journal | — |
| [2026-10-26-prompt-TOOL-dLinkedLibrary-1-5-spec-writer.md](../prompts/2026-10-26-prompt-TOOL-dLinkedLibrary-1-5-spec-writer.md) | journal | — |
| [2026-10-26-prompt-TOOL-dLinkedLibrary-1-6-spec-writer.md](../prompts/2026-10-26-prompt-TOOL-dLinkedLibrary-1-6-spec-writer.md) | journal | — |
| [2026-10-26-prompt-TOOL-dLinkedLibrary-1-fix-brief.md](../prompts/2026-10-26-prompt-TOOL-dLinkedLibrary-1-fix-brief.md) | research | TOOL-dLinkedLibrary-4 TOOL-dLinkedLibrary-6 TOOL-dLinkedLibrary-7 TOOL-dLinkedLibrary-11 TOOL-dLinkedLibrary-15 TOOL-dLinkedLibrary-16 TOOL-dLinkedLibrary-17 TOOL-dLinkedLibrary-19 TOOL-dLinkedLibrary-23 |
| [2026-10-26-prompt-TOOL-dLinkedLibrary-1-spec-brief.md](../prompts/2026-10-26-prompt-TOOL-dLinkedLibrary-1-spec-brief.md) | research | TOOL-dLinkedLibrary-2 TOOL-dLinkedLibrary-3 TOOL-dLinkedLibrary-4 TOOL-dLinkedLibrary-5 TOOL-dLinkedLibrary-6 TOOL-dLinkedLibrary-7 TOOL-dLinkedLibrary-8 TOOL-dLinkedLibrary-9 TOOL-dLinkedLibrary-10 TOOL-dLinkedLibrary-11 TOOL-dLinkedLibrary-12 TOOL-dLinkedLibrary-13 TOOL-dLinkedLibrary-14 TOOL-dLinkedLibrary-15 TOOL-dLinkedLibrary-16 TOOL-dLinkedLibrary-17 TOOL-dLinkedLibrary-18 TOOL-dLinkedLibrary-19 TOOL-dLinkedLibrary-20 TOOL-dLinkedLibrary-21 TOOL-dLinkedLibrary-22 TOOL-dLinkedLibrary-23 TOOL-dLinkedLibrary-24 TOOL-dLinkedLibrary-25 |
| [2026-10-27-prompt-TOOL-dLinkedLibrary-1-owner-review-until-no-high.md](../prompts/2026-10-27-prompt-TOOL-dLinkedLibrary-1-owner-review-until-no-high.md) | research | — |
| [2026-10-27-prompt-TOOL-dLinkedLibrary-1-owner-stop-chain.md](../prompts/2026-10-27-prompt-TOOL-dLinkedLibrary-1-owner-stop-chain.md) | research | — |
| [2026-10-27-prompt-TOOL-dLinkedLibrary-54-1-spec-writer.md](../prompts/2026-10-27-prompt-TOOL-dLinkedLibrary-54-1-spec-writer.md) | journal | TOOL-dLinkedLibrary-54 |
| [2026-10-27-prompt-TOOL-dLinkedLibrary-86-1-spec-writer.md](../prompts/2026-10-27-prompt-TOOL-dLinkedLibrary-86-1-spec-writer.md) | journal | TOOL-dLinkedLibrary-86 |
| [2026-10-27-prompt-TOOL-dLinkedLibrary-87-1-spec-writer.md](../prompts/2026-10-27-prompt-TOOL-dLinkedLibrary-87-1-spec-writer.md) | journal | TOOL-dLinkedLibrary-87 |
| [2026-10-28-prompt-TOOL-dLinkedLibrary-1-1-spec-reviewer.md](../prompts/2026-10-28-prompt-TOOL-dLinkedLibrary-1-1-spec-reviewer.md) | journal | — |
| [2026-10-28-prompt-TOOL-dLinkedLibrary-1-2-spec-writer.md](../prompts/2026-10-28-prompt-TOOL-dLinkedLibrary-1-2-spec-writer.md) | journal | — |
| [2026-10-28-prompt-TOOL-dLinkedLibrary-1-parents-crosscheck.md](../prompts/2026-10-28-prompt-TOOL-dLinkedLibrary-1-parents-crosscheck.md) | research | TOOL-dLinkedLibrary-2 TOOL-dLinkedLibrary-3 TOOL-dLinkedLibrary-4 TOOL-dLinkedLibrary-5 TOOL-dLinkedLibrary-6 TOOL-dLinkedLibrary-7 TOOL-dLinkedLibrary-8 TOOL-dLinkedLibrary-9 TOOL-dLinkedLibrary-10 TOOL-dLinkedLibrary-11 TOOL-dLinkedLibrary-12 TOOL-dLinkedLibrary-13 TOOL-dLinkedLibrary-14 TOOL-dLinkedLibrary-15 TOOL-dLinkedLibrary-16 TOOL-dLinkedLibrary-17 TOOL-dLinkedLibrary-18 TOOL-dLinkedLibrary-19 TOOL-dLinkedLibrary-20 TOOL-dLinkedLibrary-21 TOOL-dLinkedLibrary-22 TOOL-dLinkedLibrary-23 TOOL-dLinkedLibrary-24 TOOL-dLinkedLibrary-25 TOOL-dLinkedLibrary-37 TOOL-dLinkedLibrary-40 TOOL-dLinkedLibrary-43 TOOL-dLinkedLibrary-46 TOOL-dLinkedLibrary-47 TOOL-dLinkedLibrary-49 TOOL-dLinkedLibrary-51 TOOL-dLinkedLibrary-52 TOOL-dLinkedLibrary-53 TOOL-dLinkedLibrary-61 TOOL-dLinkedLibrary-64 TOOL-dLinkedLibrary-67 TOOL-dLinkedLibrary-69 TOOL-dLinkedLibrary-74 TOOL-dLinkedLibrary-75 TOOL-dLinkedLibrary-80 TOOL-dLinkedLibrary-86 TOOL-dLinkedLibrary-90 TOOL-dLinkedLibrary-91 TOOL-dLinkedLibrary-92 TOOL-dLinkedLibrary-94 TOOL-dLinkedLibrary-96 TOOL-dLinkedLibrary-97 TOOL-dLinkedLibrary-98 TOOL-dLinkedLibrary-99 TOOL-dLinkedLibrary-100 TOOL-dLinkedLibrary-101 TOOL-dLinkedLibrary-102 |
| [2026-10-28-prompt-TOOL-dLinkedLibrary-1-parents-reground.md](../prompts/2026-10-28-prompt-TOOL-dLinkedLibrary-1-parents-reground.md) | research | TOOL-dLinkedLibrary-2 TOOL-dLinkedLibrary-3 TOOL-dLinkedLibrary-4 TOOL-dLinkedLibrary-7 TOOL-dLinkedLibrary-8 TOOL-dLinkedLibrary-9 TOOL-dLinkedLibrary-10 TOOL-dLinkedLibrary-12 TOOL-dLinkedLibrary-13 TOOL-dLinkedLibrary-14 TOOL-dLinkedLibrary-16 TOOL-dLinkedLibrary-17 TOOL-dLinkedLibrary-19 TOOL-dLinkedLibrary-22 TOOL-dLinkedLibrary-23 TOOL-dLinkedLibrary-46 TOOL-dLinkedLibrary-47 TOOL-dLinkedLibrary-52 TOOL-dLinkedLibrary-74 |
| [2026-11-05-prompt-TOOL-dLinkedLibrary-1-1-spec-reviewer.md](../prompts/2026-11-05-prompt-TOOL-dLinkedLibrary-1-1-spec-reviewer.md) | journal | — |
| [2026-11-05-prompt-TOOL-dLinkedLibrary-1-2-spec-writer.md](../prompts/2026-11-05-prompt-TOOL-dLinkedLibrary-1-2-spec-writer.md) | journal | — |
| [2026-11-05-prompt-TOOL-dLinkedLibrary-1-parents-crosscheck.md](../prompts/2026-11-05-prompt-TOOL-dLinkedLibrary-1-parents-crosscheck.md) | research | TOOL-dLinkedLibrary-3 TOOL-dLinkedLibrary-4 TOOL-dLinkedLibrary-8 TOOL-dLinkedLibrary-9 TOOL-dLinkedLibrary-13 TOOL-dLinkedLibrary-22 TOOL-dLinkedLibrary-23 TOOL-dLinkedLibrary-24 TOOL-dLinkedLibrary-37 TOOL-dLinkedLibrary-47 TOOL-dLinkedLibrary-52 |
| [2026-11-05-prompt-TOOL-dLinkedLibrary-1-parents-reground.md](../prompts/2026-11-05-prompt-TOOL-dLinkedLibrary-1-parents-reground.md) | research | TOOL-dLinkedLibrary-8 TOOL-dLinkedLibrary-13 TOOL-dLinkedLibrary-22 |
| [2026-12-03-prompt-TOOL-dLinkedLibrary-1-1-prompt-writer.md](../prompts/2026-12-03-prompt-TOOL-dLinkedLibrary-1-1-prompt-writer.md) | log | — |
| [2026-12-03-prompt-TOOL-dLinkedLibrary-1-2-reviewer.md](../prompts/2026-12-03-prompt-TOOL-dLinkedLibrary-1-2-reviewer.md) | log | — |
| [2026-12-03-prompt-TOOL-dLinkedLibrary-1-3-prompt-writer.md](../prompts/2026-12-03-prompt-TOOL-dLinkedLibrary-1-3-prompt-writer.md) | log | — |
| [2026-12-03-prompt-TOOL-dLinkedLibrary-1-4-spec-writer.md](../prompts/2026-12-03-prompt-TOOL-dLinkedLibrary-1-4-spec-writer.md) | log | — |
| [2026-12-03-prompt-TOOL-dLinkedLibrary-1-5-prompt-writer.md](../prompts/2026-12-03-prompt-TOOL-dLinkedLibrary-1-5-prompt-writer.md) | log | — |
| [2026-12-03-prompt-TOOL-dLinkedLibrary-1-6-spec-writer.md](../prompts/2026-12-03-prompt-TOOL-dLinkedLibrary-1-6-spec-writer.md) | log | — |
| [2026-12-03-prompt-TOOL-dLinkedLibrary-1-asbuilt-crosscheck-a.md](../prompts/2026-12-03-prompt-TOOL-dLinkedLibrary-1-asbuilt-crosscheck-a.md) | research | — |
| [2026-12-03-prompt-TOOL-dLinkedLibrary-1-reground-brief.md](../prompts/2026-12-03-prompt-TOOL-dLinkedLibrary-1-reground-brief.md) | journal | — |
| [2026-12-04-prompt-TOOL-dLinkedLibrary-1-1-prompt-writer.md](../prompts/2026-12-04-prompt-TOOL-dLinkedLibrary-1-1-prompt-writer.md) | log | — |
| [2026-12-04-prompt-TOOL-dLinkedLibrary-1-2-spec-writer.md](../prompts/2026-12-04-prompt-TOOL-dLinkedLibrary-1-2-spec-writer.md) | log | — |
| [2026-12-04-prompt-TOOL-dLinkedLibrary-1-askfold-brief.md](../prompts/2026-12-04-prompt-TOOL-dLinkedLibrary-1-askfold-brief.md) | journal | — |
| [2026-12-05-prompt-TOOL-dLinkedLibrary-1-1-prompt-writer.md](../prompts/2026-12-05-prompt-TOOL-dLinkedLibrary-1-1-prompt-writer.md) | log | — |
| [2026-12-05-prompt-TOOL-dLinkedLibrary-1-2-spec-writer.md](../prompts/2026-12-05-prompt-TOOL-dLinkedLibrary-1-2-spec-writer.md) | log | — |
| [2026-12-05-prompt-TOOL-dLinkedLibrary-1-3-prompt-writer.md](../prompts/2026-12-05-prompt-TOOL-dLinkedLibrary-1-3-prompt-writer.md) | log | — |
| [2026-12-05-prompt-TOOL-dLinkedLibrary-1-4-spec-writer.md](../prompts/2026-12-05-prompt-TOOL-dLinkedLibrary-1-4-spec-writer.md) | log | — |
| [2026-12-05-prompt-TOOL-dLinkedLibrary-1-build-brief.md](../prompts/2026-12-05-prompt-TOOL-dLinkedLibrary-1-build-brief.md) | journal | — |
| [2026-12-05-prompt-TOOL-dLinkedLibrary-1-divergence-brief.md](../prompts/2026-12-05-prompt-TOOL-dLinkedLibrary-1-divergence-brief.md) | journal | — |
| [2026-12-05-prompt-TOOL-dLinkedLibrary-1-revision-brief.md](../prompts/2026-12-05-prompt-TOOL-dLinkedLibrary-1-revision-brief.md) | journal | — |
| [2026-12-06-prompt-TOOL-dLinkedLibrary-1-1-prompt-writer.md](../prompts/2026-12-06-prompt-TOOL-dLinkedLibrary-1-1-prompt-writer.md) | log | — |
| [2026-12-06-prompt-TOOL-dLinkedLibrary-1-2-researcher.md](../prompts/2026-12-06-prompt-TOOL-dLinkedLibrary-1-2-researcher.md) | log | — |
| [2026-12-06-prompt-TOOL-dLinkedLibrary-1-3-researcher.md](../prompts/2026-12-06-prompt-TOOL-dLinkedLibrary-1-3-researcher.md) | log | — |
| [2026-12-06-prompt-TOOL-dLinkedLibrary-1-4-researcher.md](../prompts/2026-12-06-prompt-TOOL-dLinkedLibrary-1-4-researcher.md) | log | — |
| [2026-12-06-prompt-TOOL-dLinkedLibrary-1-5-researcher.md](../prompts/2026-12-06-prompt-TOOL-dLinkedLibrary-1-5-researcher.md) | log | — |
| [2026-12-06-prompt-TOOL-dLinkedLibrary-1-6-researcher.md](../prompts/2026-12-06-prompt-TOOL-dLinkedLibrary-1-6-researcher.md) | log | — |
| [2026-12-06-prompt-TOOL-dLinkedLibrary-1-7-researcher.md](../prompts/2026-12-06-prompt-TOOL-dLinkedLibrary-1-7-researcher.md) | log | — |
| [2026-12-06-prompt-TOOL-dLinkedLibrary-1-8-researcher.md](../prompts/2026-12-06-prompt-TOOL-dLinkedLibrary-1-8-researcher.md) | log | — |
| [2026-12-06-prompt-TOOL-dLinkedLibrary-1-9-researcher.md](../prompts/2026-12-06-prompt-TOOL-dLinkedLibrary-1-9-researcher.md) | log | — |
| [2026-12-06-prompt-TOOL-dLinkedLibrary-1-routing-brief.md](../prompts/2026-12-06-prompt-TOOL-dLinkedLibrary-1-routing-brief.md) | journal | — |
| [2026-12-08-prompt-TOOL-dLinkedLibrary-1-takeover-brief.md](../prompts/2026-12-08-prompt-TOOL-dLinkedLibrary-1-takeover-brief.md) | journal | — |
| [2026-12-08-prompt-TOOL-dLinkedLibrary-1-takeover-handoff.md](../prompts/2026-12-08-prompt-TOOL-dLinkedLibrary-1-takeover-handoff.md) | log | — |
| [2026-10-26-review-TOOL-dLinkedLibrary-1-spec-audit.md](../reviews/2026-10-26-review-TOOL-dLinkedLibrary-1-spec-audit.md) | spec-audit | TOOL-dLinkedLibrary-10 TOOL-dLinkedLibrary-11 TOOL-dLinkedLibrary-12 TOOL-dLinkedLibrary-13 TOOL-dLinkedLibrary-14 TOOL-dLinkedLibrary-15 TOOL-dLinkedLibrary-16 TOOL-dLinkedLibrary-17 TOOL-dLinkedLibrary-18 TOOL-dLinkedLibrary-19 TOOL-dLinkedLibrary-2 TOOL-dLinkedLibrary-20 TOOL-dLinkedLibrary-21 TOOL-dLinkedLibrary-22 TOOL-dLinkedLibrary-23 TOOL-dLinkedLibrary-24 TOOL-dLinkedLibrary-25 TOOL-dLinkedLibrary-3 TOOL-dLinkedLibrary-4 TOOL-dLinkedLibrary-5 TOOL-dLinkedLibrary-6 TOOL-dLinkedLibrary-7 TOOL-dLinkedLibrary-8 TOOL-dLinkedLibrary-9 |
| [2026-12-14-review-TOOL-dLinkedLibrary-1-closing-diff-round1.md](../reviews/2026-12-14-review-TOOL-dLinkedLibrary-1-closing-diff-round1.md) | diff-review | TOOL-dLinkedLibrary-2 TOOL-dLinkedLibrary-3 TOOL-dLinkedLibrary-4 TOOL-dLinkedLibrary-5 TOOL-dLinkedLibrary-6 TOOL-dLinkedLibrary-7 TOOL-dLinkedLibrary-8 TOOL-dLinkedLibrary-9 TOOL-dLinkedLibrary-10 TOOL-dLinkedLibrary-11 TOOL-dLinkedLibrary-12 TOOL-dLinkedLibrary-13 TOOL-dLinkedLibrary-14 TOOL-dLinkedLibrary-15 TOOL-dLinkedLibrary-16 TOOL-dLinkedLibrary-17 TOOL-dLinkedLibrary-18 TOOL-dLinkedLibrary-19 TOOL-dLinkedLibrary-20 TOOL-dLinkedLibrary-21 TOOL-dLinkedLibrary-22 TOOL-dLinkedLibrary-23 TOOL-dLinkedLibrary-24 TOOL-dLinkedLibrary-25 TOOL-dLinkedLibrary-37 TOOL-dLinkedLibrary-38 TOOL-dLinkedLibrary-39 TOOL-dLinkedLibrary-40 TOOL-dLinkedLibrary-41 TOOL-dLinkedLibrary-42 TOOL-dLinkedLibrary-43 TOOL-dLinkedLibrary-44 TOOL-dLinkedLibrary-45 TOOL-dLinkedLibrary-46 TOOL-dLinkedLibrary-47 TOOL-dLinkedLibrary-48 TOOL-dLinkedLibrary-49 TOOL-dLinkedLibrary-50 TOOL-dLinkedLibrary-51 TOOL-dLinkedLibrary-52 TOOL-dLinkedLibrary-53 TOOL-dLinkedLibrary-54 TOOL-dLinkedLibrary-55 TOOL-dLinkedLibrary-56 TOOL-dLinkedLibrary-57 TOOL-dLinkedLibrary-58 TOOL-dLinkedLibrary-59 TOOL-dLinkedLibrary-60 TOOL-dLinkedLibrary-61 TOOL-dLinkedLibrary-62 TOOL-dLinkedLibrary-63 TOOL-dLinkedLibrary-64 TOOL-dLinkedLibrary-65 TOOL-dLinkedLibrary-66 TOOL-dLinkedLibrary-67 TOOL-dLinkedLibrary-68 TOOL-dLinkedLibrary-69 TOOL-dLinkedLibrary-70 TOOL-dLinkedLibrary-71 TOOL-dLinkedLibrary-72 TOOL-dLinkedLibrary-73 TOOL-dLinkedLibrary-74 TOOL-dLinkedLibrary-75 TOOL-dLinkedLibrary-76 TOOL-dLinkedLibrary-77 TOOL-dLinkedLibrary-78 TOOL-dLinkedLibrary-79 TOOL-dLinkedLibrary-80 TOOL-dLinkedLibrary-81 TOOL-dLinkedLibrary-82 TOOL-dLinkedLibrary-83 TOOL-dLinkedLibrary-84 TOOL-dLinkedLibrary-85 TOOL-dLinkedLibrary-86 TOOL-dLinkedLibrary-87 TOOL-dLinkedLibrary-88 TOOL-dLinkedLibrary-89 TOOL-dLinkedLibrary-90 TOOL-dLinkedLibrary-91 TOOL-dLinkedLibrary-92 TOOL-dLinkedLibrary-93 TOOL-dLinkedLibrary-94 TOOL-dLinkedLibrary-95 TOOL-dLinkedLibrary-96 TOOL-dLinkedLibrary-99 TOOL-dLinkedLibrary-100 TOOL-dLinkedLibrary-101 TOOL-dLinkedLibrary-102 TOOL-dLinkedLibrary-105 TOOL-dLinkedLibrary-106 TOOL-dLinkedLibrary-107 |
| [2026-12-14-review-TOOL-dLinkedLibrary-1-closing-diff-round2.md](../reviews/2026-12-14-review-TOOL-dLinkedLibrary-1-closing-diff-round2.md) | diff-review | TOOL-dLinkedLibrary-2 TOOL-dLinkedLibrary-3 TOOL-dLinkedLibrary-4 TOOL-dLinkedLibrary-5 TOOL-dLinkedLibrary-6 TOOL-dLinkedLibrary-7 TOOL-dLinkedLibrary-8 TOOL-dLinkedLibrary-9 TOOL-dLinkedLibrary-10 TOOL-dLinkedLibrary-11 TOOL-dLinkedLibrary-12 TOOL-dLinkedLibrary-13 TOOL-dLinkedLibrary-14 TOOL-dLinkedLibrary-15 TOOL-dLinkedLibrary-16 TOOL-dLinkedLibrary-17 TOOL-dLinkedLibrary-18 TOOL-dLinkedLibrary-19 TOOL-dLinkedLibrary-20 TOOL-dLinkedLibrary-21 TOOL-dLinkedLibrary-22 TOOL-dLinkedLibrary-23 TOOL-dLinkedLibrary-24 TOOL-dLinkedLibrary-25 TOOL-dLinkedLibrary-37 TOOL-dLinkedLibrary-38 TOOL-dLinkedLibrary-39 TOOL-dLinkedLibrary-40 TOOL-dLinkedLibrary-41 TOOL-dLinkedLibrary-42 TOOL-dLinkedLibrary-43 TOOL-dLinkedLibrary-44 TOOL-dLinkedLibrary-45 TOOL-dLinkedLibrary-46 TOOL-dLinkedLibrary-47 TOOL-dLinkedLibrary-48 TOOL-dLinkedLibrary-49 TOOL-dLinkedLibrary-50 TOOL-dLinkedLibrary-51 TOOL-dLinkedLibrary-52 TOOL-dLinkedLibrary-53 TOOL-dLinkedLibrary-54 TOOL-dLinkedLibrary-55 TOOL-dLinkedLibrary-56 TOOL-dLinkedLibrary-57 TOOL-dLinkedLibrary-58 TOOL-dLinkedLibrary-59 TOOL-dLinkedLibrary-60 TOOL-dLinkedLibrary-61 TOOL-dLinkedLibrary-62 TOOL-dLinkedLibrary-63 TOOL-dLinkedLibrary-64 TOOL-dLinkedLibrary-65 TOOL-dLinkedLibrary-66 TOOL-dLinkedLibrary-67 TOOL-dLinkedLibrary-68 TOOL-dLinkedLibrary-69 TOOL-dLinkedLibrary-70 TOOL-dLinkedLibrary-71 TOOL-dLinkedLibrary-72 TOOL-dLinkedLibrary-73 TOOL-dLinkedLibrary-74 TOOL-dLinkedLibrary-75 TOOL-dLinkedLibrary-76 TOOL-dLinkedLibrary-77 TOOL-dLinkedLibrary-78 TOOL-dLinkedLibrary-79 TOOL-dLinkedLibrary-80 TOOL-dLinkedLibrary-81 TOOL-dLinkedLibrary-82 TOOL-dLinkedLibrary-83 TOOL-dLinkedLibrary-84 TOOL-dLinkedLibrary-85 TOOL-dLinkedLibrary-86 TOOL-dLinkedLibrary-87 TOOL-dLinkedLibrary-88 TOOL-dLinkedLibrary-89 TOOL-dLinkedLibrary-90 TOOL-dLinkedLibrary-91 TOOL-dLinkedLibrary-92 TOOL-dLinkedLibrary-93 TOOL-dLinkedLibrary-94 TOOL-dLinkedLibrary-95 TOOL-dLinkedLibrary-96 TOOL-dLinkedLibrary-97 TOOL-dLinkedLibrary-98 TOOL-dLinkedLibrary-99 TOOL-dLinkedLibrary-100 TOOL-dLinkedLibrary-101 TOOL-dLinkedLibrary-102 TOOL-dLinkedLibrary-105 TOOL-dLinkedLibrary-106 TOOL-dLinkedLibrary-107 |

<!-- /gen:spec-records -->

## 1. Goal

The decision index holds the wrong things and instructs no one: 258 live rows at `ded0de967`
(DERIVED: `tools/memory-tree/row_grammar.py#derive_row_re` over the log's unfenced lines, S5's
selector), a few of them major decisions or features others must reuse, none carrying a reuse
instruction, and recall opened the file 0 times in 121 opens (gap-mem-02). No reuse instruction
reaches an agent: each dossier's `## Reuse affordance` block holds the facts and no instruction
carries them (gap-mem-03). Layer-memory's section "[decisions] Decisions, split by what each one is"
(`memory/builds/dClosedLoop/build/2026-10-15-build-PLAY-dClosedLoop-1-layer-memory.md`, cited below
as layer-memory) splits the index by what each row is: a reuse entry becomes a
level-3 instruction unit beside its dossier, the log keeps major product decisions only, every other
row goes to its true home after two raters agree on it at kappa 0.8 or better (layer-memory point 3), and the charter's
`[records]` rule says so. This unit lands those four, with `decisions.major` and `reuse.propose` and the
`decision` record kind.

## 2. Scope (IN)

- **S1** — The reuse entry (shared interface I1). A part file `memory/map/features/<feature>.reuse.toml`
  beside the dossier `<feature>.md`, or `memory/map/conventions/<name>.reuse.toml` for a convention
  that crosses features, holding one `[[unit]]` table in PLAY-dOrderedCharter-9 S1's field set and
  its `[unit.reuse]` table (§4 "The entry"): `tag` `unit.reuse.<stem>`, `level` 3, `type` `directive`,
  `budget` `line`, `text` opening `MUST`, `owner` the build that made it; and in `reuse` the six facts,
  `tag` (`feature.<name>`), `needs`, `anchors`, `date`, `build` and `decision`. A feature anchor is
  spelled `gov:feature feature.<name>`, the full tag, the one form
  `tools/playbook/record_extract.py#FEATURE_RE` reads (TOOL-dLinkedLibrary-4 §8 F8). One reader,
  `read_reuse_entries(root)` in `tools/memory-tree/reuse_entries.py`, returns every entry with its state
  (S3) for every later reader. Observed by AC1.
- **S2** — The entry check, `check_reuse_entries(root)`, run as `python reuse_entries.py check` and
  called once from `tools/memory-tree/gen_build_index.py#cmd_check`, beside the
  `research_returns.check_research_returns` block and `print_library_verdicts` that units 13 and 6
  landed there, its findings under its own block `build-index VERDICT — reuse entry`: a part that does not parse, holds other than one `[[unit]]`, or
  whose `tag` is not `unit.reuse.<file stem>`; a `level` other than 3, a `type` other than `directive`
  or a `text` not opening `MUST`; a `reuse` table missing one of the six keys; a feature part whose
  `reuse.tag` is not `feature.<stem>` or with no dossier `<stem>.md` beside it; a `build` naming no
  build folder; a `decision` naming no row of the log or its archive and not reading `none — <why>`.
  Observed by AC2.
- **S3** — Proposed with the build, rendered once accepted. `python reuse_entries.py propose --name
  <n> (--feature | --convention) --text "<MUST …>" --need <phrase>… --anchor <site>… --build <slug>
  --unit <id> [--decision <id>]` composes the part, runs PLAY-dOrderedCharter-15 S2's `instructions_edit.py
  propose` over it, and writes the proposal record
  `memory/builds/<slug>/build/<date>-build-<unit id>-reuse-proposal-<n>.md` (`**Serves:** log <unit
  id>`, the value every writer writes, `journal` its read-only alias, TOOL-dTotalRecall-18 S7, S8)
  with the line `**Caused-by:** <unit id>` directly under the Serves line, as `tools/roles/handoff.py`
  writes its `log` heads: `tools/memory-tree/record_causes.py#check_causes` reds a new record of a
  kind with no `root` that names no cause, and `#check_cause_writers` reds a tool file whose
  `**Serves:** ` literal has no `Caused-by` within three lines. The record holds
  the part in a `toml` fence and the apply command `propose` printed; it writes nothing
  under the map. The module writes the record itself, as `handoff.py` writes its `log` heads
  (TOOL-dTotalRecall-18 S8): TOOL-dTotalRecall-2's door renders only the `**Serves:**` line and one
  `- **<Key>:** ` line per field (its S3), so it cannot write the fence. `python reuse_entries.py accept <proposal>` runs that apply command, whose write
  `instructions.edit` admits only with the owner's proof (PLAY-dOrderedCharter-15 S3), and only on its
  success appends `- **Disposition:** accepted <date>` to the proposal; `reject <proposal> --why
  "<reason>"` appends `- **Disposition:** rejected <date> — <why>` and writes no part. An entry's state
  is `accepted` for a part on disk, `proposed` for a proposal with no disposition and `rejected` for a
  rejected one; only an accepted part is an instruction unit, so only it renders into work orders.
  While §8 F1's ask is open, `tools/playbook/instructions_edit.py#read_target` refuses the part's
  path as a `--manifest` naming no kit id or `overlay`, exit 2, so live `propose` and `accept` each
  read that refusal, print one line naming §8 F1's ask to dOrderedCharter, write nothing (no
  proposal record, no disposition, no part) and exit 2, as §8 F8 settles it. Observed by AC3, whose
  cases run against the stub.
- **S4** — `reuse.propose`, read by `read_policy_value("reuse.propose", root)`, the memory-tree
  kit's one policy read, `tools/memory-tree/tree_lib.py#read_policy_value`, which TOOL-aNimbleMend-8
  landed and which runs `policy.py
  get` as a subprocess, since a kit imports no sibling kit (PLAY-dOrderedCharter-7 §4 "The policy reads").
  It returns the one token `get` prints, raises `LookupError` where no policy kit resolves beside the
  kit and `ValueError` where the reader refuses. On `LookupError` each reader of this unit takes its
  key's catalogue default and says so on stderr, as `tools/memory-tree/ratchet.py` reads
  `retrofit.widen`; a `ValueError` is the verb's refusal, exit 2:
  `derive_owed_units(root, slug)` and `python reuse_entries.py owed <slug>` print the units of a
  build that owe a reuse line when they close: under `new-seam`, the default, each unit whose
  spec's §10 records `no existing seam fits`; under `every-unit`, every unit of the build's roster; under `owner-asks`, none,
  with the line `reuse.propose: owner-asks — the owner names the features to enter`. Its catalogue row,
  the `[[key]]` table whose `name = "reuse.propose"` in `tools/policy/catalogue.toml`, gains `summary`
  and `usage`. Observed by AC4.
- **S5** — The rubric and the agreement (shared interface I2), `tools/memory-tree/decision_rubric.py`:
  `CLASSES`, the six classes of §4 "The rubric" with each one's home; `RUBRIC`, the questions a rater
  answers per row; `derive_kappa(rows_a, rows_b)`, Cohen's kappa over the class labels of two raters,
  refusing two label sets over different row ids or an empty set; `python decision_rubric.py rows`,
  printing each live row of `memory/DECISIONS.md` as `<id>\t<text>`, selected as
  `tools/memory-tree/row_grammar.py#derive_decision_rows` selects a log row: `derive_row_re(conf)`
  matched over `unfenced_lines` of the file, the one row regex check 24's rotation also reads, so the
  population routed and the population rotated are one. `row_grammar.parse_row`, which rev-6 named,
  parses status rows and selects none of the log's rows (DERIVED: 0 of the 258 at `ded0de967`); and
  `python decision_rubric.py agree <labels-a> <labels-b>`,
  printing `kappa <k> over <n> rows · pass` at 0.8 or above and exiting 0, else `· revise` and exiting
  1, then one line per split row. Observed by AC5.
- **S6** — The re-run. On `revise`, the routing step (§4 "Migration") revises `RUBRIC` in a commit, draws one row through
  TOOL-dDeclaredLoop-30 S3's `python tools/loop/budget.py draw --build dLinkedLibrary --cause
  re-dispatch --item TOOL-dLinkedLibrary-1`, and re-runs both raters; `decision_rubric.py redraw` is
  that draw, printing the budget line, and on `exhausted` (exit 3) it prints `rework budget spent`
  and the driver verb `unattended.sh --exhausted dLinkedLibrary`, and exits 3, so the run ends as
  `flow.on-exhausted` says, the ending TOOL-dDeclaredLoop-31 S3's.
  No row moves until `agree` prints `pass`. Observed by AC6.
- **S7** — `decisions.major`, read through the same adapter by `decision_rubric.py route`: under
  `author-rubric`, the default, the raters' agreed class settles a row; under `author-owner-ratifies`,
  an agreed `major` row is settled only by the owner's `ratified` mark on its line of the routing
  record; under `owner-only`, a row the raters class `major` or split on is settled only by the
  owner's ruling there. A split row is the owner's under every value: layer-memory point 3, "the
  owner rules on each row they disagree on". Its catalogue row, the `[[key]]` table whose
  `name = "decisions.major"`, gains `summary` and `usage`. Observed by AC7.
- **S8** — The move. `python decision_rubric.py route <labels-a> <labels-b> [--rulings <file>]`,
  refused unless `agree` passes, writes the routing record
  `memory/builds/dLinkedLibrary/build/<date>-build-TOOL-dLinkedLibrary-1-decision-routing.md`: one
  table row per log row, its two labels, its settled class or `awaiting the owner`, and its home. Each
  settled row of a class other than `major` whose home the raters both named leaves the log by the
  existing rotation, byte-identical, into `memory/archive/DECISIONS.<date>.md`, with the rotation note
  at the log's head that check 10 reads; the log gains one row, `TOOL-dLinkedLibrary-1`, naming the
  archive and the routing record, ending in one `· decides=record-kind.decision` segment, the form
  unit 22 built (I6): `tools/memory-tree/row_grammar.py#DECIDES_SEGMENT_RE` reads a segment only
  after a `·`, and `python tools/memory-tree/row_grammar.py --decisions` grades its target through
  the edge grammar, which admits `record-kind.decision` (DERIVED: `derive_target_fault` answers none
  at `ded0de967`). The row stays inside check 7's `ENTRY_CAP_CHARS`, 300 in
  `tools/memory-tree/check-memory-hygiene.sh` (PINNED). Major rows, unsettled rows and rows whose home the raters disagree on stay. `route` runs
  in the routing step over the live log, and in the fixture over a planted one. Observed by AC8, and
  live by AC13.
- **S9** — The `decision` record kind, as §8 F5 settled it: one `[[record-kind]]` row appended by
  hand after the last row of `tools/memory-tree/record-kinds.toml`, in the column order the file's
  head comment states, every column TOOL-dTotalRecall-18 S1 requires:

  ```toml
  [[record-kind]]
  name = "decision"
  tag = "record.decision"
  layer = "layer.memory"
  home = "memory/DECISIONS.md"
  id-rule = ""
  schema = { form = "rows", fields = [] }
  writer = "hand"
  readers = []
  readers-none = "no work-order read key hands the log; recall and TOOL-dLinkedLibrary-5's views read it"
  lifecycle = "append-only"
  check = "memory hygiene"
  purpose = { text = "the log of major product decisions; every other decision row lives in its own home", source = "<path>:<line>" }
  ```

  `schema` is spelled as the registry's other `rows` rows spell it (the `backlog-row` row's among
  them). `lifecycle` is `append-only` because the log's head says "a landed row is never edited".
  The purpose `source` is the registry's `<path>:<line>` grammar
  (`tools/memory-tree/record_kinds.py#check_purpose_cell`), filled at the pass with the layer-memory
  line opening point 2, "The decision log keeps major product decisions only.", read there and then.
  The same pass deletes the `not-records` entry `{ glob = "memory/DECISIONS.md", … }`
  (TOOL-dTotalRecall-53), and runs `python tools/memory-tree/record_kinds.py --write`, which
  re-renders the `gen:record-kinds` region of `tools/memory-tree/HYGIENE.template.md`
  (`record_kinds.py#write_kind_region`), carried into `memory/HYGIENE.md` with S10's render. No
  `record_kinds.py new` call is made: `NEW_FORMS` holds no `rows`. Node `record-kind.decision`; its
  writer stays `hand`, which TOOL-dTotalRecall-2 S9 keeps on a row whose form is not `fields`, until
  dScopedBuild's `build.distill` appends a major fork's row. Observed by AC9.
  **Readers:** by name: `tools/memory-tree/record_kinds.py`, whose `read_not_record_globs` reads the
  `not-records` list whole · by value: `check_homeless_records` in that module, which counts a file a
  row's home admits as homed before it reads the list, so the entry's removal moves the log from the
  no-record share to the homed share and changes no verdict.
- **S10** — The map root admits the conventions folder: check 3's map arm in
  `tools/memory-tree/check-memory-hygiene.sh`, the case line
  `F:README.md|F:FOUNDATION.md|F:baseline.txt|F:affordance-exempt.txt|D:features|D:generated) ;;`,
  adds `D:conventions`, and the "Codebase-map interop" prose of `tools/memory-tree/HYGIENE.template.md` names it, re-rendered into
  `memory/HYGIENE.md`. Observed by AC10.
- **S11** — The `[records]` rule reworded. Its text is no longer in
  `coding-governance-agents.template.md`: it is the `line` of the `[[practice]]` row whose
  `tag = "practice.records"` in `tools/playbook/practices.toml`, rendered into `AGENTS.md` as the
  line opening `- [records] ` by `tools/playbook/render_playbook.py`. The new `line`: "Record each
  decision as made, log a major one, make a reusable feature or convention a reuse entry, keep an
  experiment's instruments beside its results, and commit them before the push and wrap-up." It is
  197 bytes (DERIVED), inside `tools/playbook/core.py#PRACTICE_LINE_MAX`, 200 (PINNED); rev-6's
  sentence measured 224 (DERIVED) and would red `core practices conformance`. It adds 60 bytes
  (DERIVED) to `AGENTS.md`, which measures 24146 CR-stripped at `ded0de967` (DERIVED) against its
  23375 row in `tools/template-size-limits.txt` (PINNED), graded as a warn while `budgets.enforce`
  is `warn`. The row's `[practice.reach]` table is unchanged. Observed by AC11.
- **S12** — The fixtures: `python reuse_entries.py --fixture [--plant <case>]`, cases `entry`,
  `bad-tag`, `no-dossier`, `bad-decision`, `propose`, `accept-unproven`, `reject`, `owed-new-seam`,
  `owed-every-unit`, `owed-owner-asks`; and `python decision_rubric.py --fixture [--plant <case>]`,
  cases `kappa`, `kappa-perfect`, `revise`, `exhausted`, `route`, `ratifies`, `owner-only`. Each
  module exports `PLANTS` and `run_fixture(plant) -> (lines, exit)`, the shape
  `tools/memory-tree/research_returns.py#run_fixture` has. A case that reads a policy key (the three
  `owed-*`, `route`, `ratifies`, `owner-only`) builds a throwaway git repository with a planted
  `.governance/policy.toml`, committed, since `get` reads the landed policy and never the working
  tree (PLAY-dOrderedCharter-7 §4); every other case writes a plain temporary directory, with stub
  `instructions_edit.py` and `budget.py` answering as their specs state. `gen_build_index.py` imports
  both modules beside `research_returns` and `library_views`, and its `cmd_selftest` runs one arm
  per case, `for case in (None, *<module>.PLANTS)`, as units 13 and 6 do. Every case that runs
  `route` (`route`, `ratifies`, `owner-only`) labels its rows so `agree` passes: a split row sits
  beside enough agreed rows to keep the kappa at S5's `pass` threshold, as AC8's rows do (§8 F7). Every function either module
  defines, a nested one included, leads with a verb `python tools/lexicon/lexicon.py --suggest <name>
  --as py.function` answers OK (the class of TOOL-dLinkedLibrary-6's red-fix 8). Observed by AC1 to AC8.
- **S13** — The docs: `tools/memory-tree/README.md` names both modules and their verbs. No kit
  version moves and no `gov:kit` marker is touched: the lander mints kit versions at landing
  (`tools/push-main.sh`, its head comment "KIT VERSIONS ARE MINTED HERE, NOT ON A BRANCH").
  NOT OBSERVED by a criterion: prose, graded by `memory hygiene`.
- **S14** — The verdict epoch's delegates. `gen_build_index.py` newly imports `reuse_entries` (S2,
  S12) and `decision_rubric` (S12), so both join `DELEGATES` in
  `tools/memory-tree/check-verdict-epoch.sh`, each with its `# TOOL-dLinkedLibrary-1:` comment line
  above the list, as `research_returns.py` and `library_views.py` did; without them the gate's
  import-closure walk exits 2 naming each (the class of TOOL-dLinkedLibrary-13's red-fix 7).
  Observed by AC14.

## 3. Non-goals (OUT)

- The holds-now and reuse views: TOOL-dLinkedLibrary-5 renders both from S1's reader and the log.
- `build.distill`, `build.ratify` and `deploy.distill`, which append and confirm a major fork's row
  at landing: dScopedBuild's and dShippedRelease's, reading `decisions.major` there.
- The witness that a closing unit carries its reuse line: dScopedBuild's `build.unit-pass`, which
  calls S4's `derive_owed_units`.
- The `gov:feature` anchors and their both-ways check with entries: TOOL-dLinkedLibrary-4.
- Seeding proposals from the dossiers' seam lines: TOOL-dLinkedLibrary-19, through S3's verb.
- Rewriting the charter's facts line about `memory/DECISIONS.md`, which the layer names and the clause
  does not.
- Copying a routed row's text into its home: a row moves only where its home already holds the fact
  (§4 "The move").

### Edges

- **consumes-from** `TOOL-dLinkedLibrary-22` — `decides`, the `· decides=<target>` segment `row_grammar.py#DECIDES_SEGMENT_RE` reads and `row_grammar.py --decisions` grades, which S8's pointer row carries
- **hands-off** `TOOL-dLinkedLibrary-5` — `reuse.toml`, the entries `read_reuse_entries` returns for the reuse view
- **hands-off** `TOOL-dLinkedLibrary-4` — `reuse.toml`, the entries whose `anchors` the both-ways check joins to `gov:feature` anchors
- **hands-off** `TOOL-dLinkedLibrary-2` — `reuse.toml`, the entries the house index digests
- **hands-off** `TOOL-dLinkedLibrary-8` — `derive_kappa`, the two-rater agreement `adopt.decisions` calls
- **hands-off** `TOOL-dLinkedLibrary-19` — `reuse.toml`, the `propose` verb each dossier's `seam:` line seeds an entry through
- **consumes-from** external — PLAY-dOrderedCharter-9 S1 and S4, -15 S2 and S3, -20 S1 (the unit row, `propose`, `add`, `instructions.edit`, the schema check); TOOL-dDeclaredLoop-30 S3 and -31 S3 (the draw and the ending); TOOL-dTotalRecall-1 S9 (the registry S9's row joins), -16 S2 and -18 S1 (its purpose and columns), -18 S7 and S8 (the `log` value), -19 and -36 S3 (the cause checks S3's head answers) and TOOL-aNimbleMend-8 (the memory-tree policy read, `tools/memory-tree/tree_lib.py#read_policy_value`); each DEFERRED at base and built before this build run
- **hands-off** external — §8 F1's ask to dOrderedCharter, without which S3's `propose` and `accept` refuse naming it and write nothing (§8 F8)
- **hands-off** `TOOL-dLinkedLibrary-38` — `check_reuse_entries` and `propose`, whose feature rule unit 38 keys on the part name's stem before its first dot (id 1 of the round-1 spec audit)
- **hands-off** `TOOL-dLinkedLibrary-52` — `decision_rubric.py`, whose labels reader and settler unit 52 exports for the adopt program, and the pointer row whose segment lead it fixes (ids 38, 19)
- **hands-off** `TOOL-dLinkedLibrary-59` — `decision_rubric.py` and S8's routing record, which unit 59's `log-diff` reads to class the log's removed lines (id 1 of the spec audit of units 37 to 53)
- **hands-off** `TOOL-dLinkedLibrary-60` — `propose` and `--feature`, whose valued form unit 60 adds before unit 19's pass (id 2 of the spec audit of units 37 to 53)
- **hands-off** `TOOL-dLinkedLibrary-64` — `accept`, which unit 64 guards with `--anchor-absent-ok` (id 6 of the spec audit of units 37 to 53)

## 4. Design

### Evidence

- `memory/DECISIONS.md` holds 258 live rows at `ded0de967` (DERIVED, S5's selector; 213 at
  `82a392696`, PINNED), one rotation note, "> **Rotated 2026-08-10** — 79 rows moved byte-identical",
  and the rule "a landed row is never edited". The clause says 200: the departure is
  `2026-10-26-build-TOOL-dLinkedLibrary-1-deviation-11.md`.
- The map root is sanctioned by name (check 3's map arm, S10), so `conventions/` reds today.
  `tools/codebase-map/map_lib.py#load_map_tree` reads `features/*.md` only, so a `.reuse.toml` part
  beside a dossier is never read as one.
- The facts to carry: each dossier's `## Reuse affordance` block, parsed by
  `tools/codebase-map/map_lib.py#parse_affordance`, and its `decisions = [...]` key
  (`tools/codebase-map/map_lib.py#parse_dossier`).
- `decisions.major` and `reuse.propose`, `[[key]]` rows of `tools/policy/catalogue.toml`, are owned
  by dLinkedLibrary, carry no `summary` or `usage`, and are listed in
  `tools/policy/unsummarised-keys.txt`.

### The entry

```toml
# memory/map/features/media-picker.reuse.toml
[[unit]]
tag = "unit.reuse.media-picker"
level = 3
type = "directive"
scope = ["reader.every"]
trigger = "always"
budget = "line"
text = "MUST reuse the media picker wherever an image, video or media selector is needed."
owner = "dExampleBuild"

[unit.reuse]
tag = "feature.media-picker"
needs = ["media selection", "a new page"]
anchors = ["gov:feature feature.media-picker"]
date = "2026-10-26"
build = "dExampleBuild"
decision = "none — the build's own spec settles it"
```

`needs` is what `reuse.delivery` matches a build's needs against (TOOL-dLinkedLibrary-2); `anchors`
the sites TOOL-dLinkedLibrary-4 joins both ways; `decision` the log row that made it, or `none — <why>`.

### The rubric

| Class | Home | A row moves when |
|---|---|---|
| `major` | the log | never: it stays |
| `reuse` | a reuse entry, S1 | its proposal is recorded |
| `owner-ruling` | the policy value it set, `policy:<key>` | the key's catalogue row or policy file holds it |
| `process-rule` | the method or protocol text, a path | that text states it |
| `waiver` | the gate's row registry, a path | the registry holds the row |
| `minor` | the build's own records, or a gotcha | the named record holds it |

A rater's labels file is a record under this build, `…-decision-labels-a.md` or `-b.md`, holding in a
fence one line per row, `<id>\t<class>\t<home>`. The raters are two `gov-researcher` agents in its
`twin` shape, which the main loop dispatches in the routing step (§4 "Migration"), each handed
`RUBRIC` and `rows`'s output, neither the other's return. The role writes nothing and runs no gate
(its row in `.claude/roles.json`: `writes` `none`, `gates` empty), so under the build method's rule
that a pass runs no gate beyond its role's allowlist each rater only reads and returns its labels;
the main loop writes each return as that labels record.

### The agreement

`derive_kappa` computes `(p_o - p_e) / (1 - p_e)`, `p_o` the share of rows with one class from both
raters and `p_e` the sum over classes of the product of each rater's share; where `p_e` is 1 and the
labels agree it returns 1.0. A row two raters class alike but home differently is agreed on class
and stays in the log (S8).

### The move

```
- **TOOL-dLinkedLibrary-1** — the log keeps major decisions only: <n> rows rotated to archive/DECISIONS.<date>.md, each row's home in builds/dLinkedLibrary/build/<routing record> · decides=record-kind.decision
```

Rotation keeps every id resolvable: check 18 resolves a gotcha's `decision:` over every id the corpus
defines, archive included (`tools/memory-tree/gotchas.py#load_defined_ids`, through `corpus_ids`'
walk), and the rotation is byte-identical, as the 2026-08-10 rotation of 79 rows was (the log's
rotation note). `ROTATION_MODE` is `cut` here, so check 24 grades that no rotated id stays in
the live index.

### Inventory

| Minted | Kind | Lexicon cell |
|---|---|---|
| `reuse_entries.py`, `decision_rubric.py` | modules, `tools/memory-tree/` | none |
| `read_reuse_entries`, `check_reuse_entries`, `derive_owed_units` | functions, `reuse_entries.py` | `py.function`, `--suggest` OK at `ded0de967` |
| `propose`, `accept`, `reject`, `owed`, `check` | verbs of `reuse_entries.py` | none |
| `derive_kappa` | function, `decision_rubric.py` | `py.function`, `--suggest` OK at `ded0de967` |
| `run_fixture`, `PLANTS` | one of each per module, the fixture seam | `py.function` OK for `run_fixture`; none |
| `CLASSES`, `RUBRIC` | constants, `decision_rubric.py` | none: no `py.constant` cell is declared |
| `rows`, `agree`, `redraw`, `route` | verbs of `decision_rubric.py` | none |
| `<name>.reuse.toml`, `memory/map/conventions/` | file grammar and folder | none |
| `- **Disposition:**` | proposal record field | none |
| the pointer row | a log row under this unit's id | none |
| `decision` | registry row, node `record-kind.decision` | none |

### Migration

The routing is the migration, run as this unit's routing step, as §8 F6 settles it: the build pass
lands the tooling, S1 to S14, and commits it; the main loop then runs the routing step over the
live log before the unit closes. The step runs `rows`, dispatches the two raters (§4 "The rubric"),
writes their two labels records, runs `agree`, and on `revise` revises `RUBRIC` in a commit and
`redraw`s (S6) before re-dispatching. On `pass` it runs `route`, whose write is the routing record,
the archive file, the rotation note and the pointer row, and commits them with the labels records.
A split or owner-held row stays in the log as `awaiting the owner` (S7, S8), asked through
`handoff.py owner-question`, so the step never waits on the owner to finish. On `exhausted` it
commits the labels records and moves nothing, and the run ends as `flow.on-exhausted` says.

The suite's cost. S12's arms lengthen the `build-index selftest` leg, whose manifest `ceiling` is
350 s (DERIVED: that leg's row in `tools/gate-legs.json`). At `ded0de967`, one throwaway git
repository, `research_returns.py --fixture --plant select`, took 3.3 s (DERIVED). This unit's
nineteen arms build six git repositories and thirteen plain directories, near 35 s (DERIVED: six
at 3.3 s, thirteen near 1 s, DERIVED). TOOL-dLinkedLibrary-6's arms are near 92 s and -13's near
51 s (DERIVED by unit 6's own spec, never re-measured); 92 s and 51 s are DERIVED, not timed. The close times the leg once with all three
sets in it. Over 350 s (PINNED), the unit raises no ceiling, since a declared ceiling is the
owner's to move (`doc.build-method#m3-forks-the-decision-rule-and-the-limit-of-your-authority`):
the close parks it as an owner question carrying the measured time.

### Rollout

Live at landing. A tree with no map has no entries and S2 reads none; `propose --convention` and
`--feature` refuse there, naming the map. Until dOrderedCharter lands §8 F1's ask, live `propose`
and `accept` refuse naming that ask, exit 2, and write nothing (S3, §8 F8): no proposal record is
written, so S1's reader returns no `proposed` entry from a live run until then.

### Files touched (estimate)

- `tools/memory-tree/reuse_entries.py`: new, S1 to S4, S12
- `tools/memory-tree/decision_rubric.py`: new, S5 to S8, S12
- `tools/memory-tree/gen_build_index.py`: the two imports, S2's call in `cmd_check`, S12's arms in `cmd_selftest`
- `tools/memory-tree/check-verdict-epoch.sh`: S14, both modules joining `DELEGATES`
- `tools/memory-tree/record-kinds.toml`: S9's row, appended by hand, and the `not-records` entry for `memory/DECISIONS.md` deleted
- `tools/memory-tree/check-memory-hygiene.sh`: S10
- `tools/memory-tree/HYGIENE.template.md` and its render `memory/HYGIENE.md`: S10, and S9's `--write` of the `gen:record-kinds` region
- `tools/memory-tree/README.md`: S13
- `tools/policy/catalogue.toml`: the two rows' `summary` and `usage`
- `tools/policy/unsummarised-keys.txt`: drained by `policy.py lists --write`
- `help/reference/policy.md`: the two keys' sections, rendered from the catalogue rows by `python tools/playbook/render_playbook.py --reference`
- `tools/playbook/practices.toml` and its render `AGENTS.md`: S11
- `memory/guides/SESSION-KICKOFF.md`: the manifest's re-stamp, since its `watch:` line lists
  `tools/memory-tree/check-memory-hygiene.sh`, which S10 edits, as TOOL-dLinkedLibrary-6's pass
  re-stamped it (`68bc8e3d5`)
- the routing step, after the build pass: `memory/DECISIONS.md` (the rotation note and the pointer row), `memory/archive/` (the new archive file), and under `memory/builds/dLinkedLibrary/build/` the two labels records and the routing record

### Alternatives rejected

- **A pointer row per routed row.** Each would need its own id in a family that mints one per unit,
  and the log would grow by the rows it sheds; one row naming the archive and the routing record keeps
  every id resolvable.
- **The entry's facts as top-level unit keys.** PLAY-dOrderedCharter-20 S1 reds an unknown key; one
  nested table is one admission to ask for.
- **The proposal written straight into the part.** It would put an unaccepted instruction where the
  instruction layer reads, bypassing `instructions.edit`'s one door.

## 5. Production-readiness checklist

- security — the one new instruction write goes through PLAY-dOrderedCharter-15's command and its
  owner proof; an agent's `accept` writes nothing. A rater reads rows and writes its labels record only.
- perf / scale — `rows` reads one file; `derive_kappa` is linear in the rows; S2 reads the parts, 0
  at base.
- error / empty / loading states — `agree` refuses mismatched or empty label sets; `route` refuses
  before `pass`; `propose` and `accept` refuse naming §8 F1's ask, exit 2, writing nothing, while
  the instruction layer lists no part (§8 F8).
- observability — the routing record lists every row, its labels and its fate; every budget draw is
  a transition row.
- risks — a mis-rated row leaves the log for the archive, where its id still resolves and the routing
  record names its home; the owner rules on every split.
- testing — S12's fixture cases, run by `gen_build_index.py --selftest`, their cost in §4
  "Migration"; the live routing observed by AC13.
- migration — the routing step, §4 "Migration" and §8 F6.
- user docs — the memory-tree README; `help/reference/policy.md`, rendered from the catalogue rows.

## 6. Acceptance criteria

- **AC1** — When `python reuse_entries.py --fixture --plant entry` runs over a feature part, a
  convention part and a proposal record, `read_reuse_entries` returns three entries with states
  `accepted`, `accepted` and `proposed`, each carrying the six `reuse` facts.
  Red when: an entry's state or a fact is lost.
- **AC2** — When the plants `bad-tag`, `no-dossier` and `bad-decision` run, `python reuse_entries.py
  check` exits 1 naming the part and the finding of S2 each plants; with no plant it exits 0.
  Red when: a part whose tag misnames its file, a feature part with no dossier, or a decision naming
  no row passes.
- **AC3** — When the plant `propose` runs `propose` against the stub `instructions_edit.py`, the build
  folder gains the proposal record and no file under the map changes; under `accept-unproven`, with
  the stub refusing the write as an unproven caller, `accept` leaves the proposal without a
  `Disposition` line and writes no part; under `reject`, the record gains `rejected` and no part.
  Red when: an unproven `accept` writes a part or marks the proposal accepted.
- **AC4** — When the plants `owed-new-seam`, `owed-every-unit` and `owed-owner-asks` each set
  `reuse.propose` in a planted, committed `.governance/policy.toml` over a build of three units, one of whose
  §10 records `no existing seam fits`, `python reuse_entries.py owed tFix` prints that one unit, all
  three, and the `owner-asks` line in turn.
  Red when: a value's selection differs, or an unset key reads other than `new-seam`.
- **AC5** — When `python decision_rubric.py --fixture --plant kappa` runs `agree` over four rows
  labelled `major minor minor waiver` and `major minor waiver waiver`, it prints `kappa 0.636 over 4
  rows · revise`, names the third row, and exits 1; under `kappa-perfect` it prints `kappa 1.000` and
  `pass`.
  Red when: the kappa differs from Cohen's, or a split row is not named.
- **AC6** — When the plant `revise` runs `redraw` against a stub budget with draws left, the stub
  records one `re-dispatch` draw for `TOOL-dLinkedLibrary-1`; under `exhausted`, `redraw` prints `rework
  budget spent` naming `--exhausted dLinkedLibrary` and exits 3, and `route` still refuses.
  Red when: a re-run draws nothing, or rows move after the budget is spent.
- **AC7** — When the plants `ratifies` and `owner-only` set `decisions.major` to
  `author-owner-ratifies` and `owner-only` over a routing whose raters agree a row is `major`, `route`
  lists that row `awaiting the owner` until the rulings file marks it; with the key unset the same row
  is settled `major`.
  Red when: a value other than `author-rubric` settles a major row without the owner.
- **AC8** — When the plant `route` runs over ten rows, six `major`, two `waiver` with one home, one
  `minor` with two homes, and one split, `minor` from rater a and `waiver` from rater b, `agree`
  prints `kappa 0.821 over 10 rows · pass` (DERIVED: §4 "The agreement"'s formula, p_o = 9/10, p_e = (6·6 + 2·3 + 2·1)/100 = 0.44, (0.9 − 0.44)/(1 − 0.44) = 0.8214);
  `route` then runs, the archive holds the two waiver rows byte-identical, the log keeps the other
  eight, the split row among them as `awaiting the owner`, and gains one pointer row inside
  `ENTRY_CAP_CHARS` whose `row_grammar.DECIDES_SEGMENT_RE` match reads `record-kind.decision`, and
  the routing record lists all ten with their fates.
  Red when: `route` refuses this plant, a major, split or home-disputed row leaves the log, or a moved row's bytes change.
- **AC9** — When `python tools/memory-tree/record_kinds.py --check` runs at this unit's tip, it exits
  0 with the `decision` row present and its `gen:record-kinds` region current, and
  `grep -c 'memory/DECISIONS.md' tools/memory-tree/record-kinds.toml` prints 1, the row's `home`.
  Red when: the row is missing, lacks a column TOOL-dTotalRecall-16 or -18 requires, the region is
  stale, or the `not-records` entry for the log stays.
- **AC10** — When `bash tools/memory-tree/check-memory-hygiene.sh --only 3` runs at this unit's tip
  with a convention part tracked, it prints no `unexpected entries` line naming `conventions`.
  Red when: check 3 refuses the folder.
- **AC11** — When `grep -n "^- \[records\]" AGENTS.md` runs after `python
  tools/playbook/render_playbook.py` renders the charter, it prints S11's sentence, the
  `practice.records` row's `line` in `tools/playbook/practices.toml` reads the same, and
  `python tools/playbook/core.py kinds practice` prints `practices conformance · green`.
  Red when: the rendered rule differs from the row, keeps the old wording, or passes `PRACTICE_LINE_MAX`.
- **AC12** — When `python tools/policy/policy.py get decisions.major` and `get reuse.propose` run with
  no policy file setting them, they print `author-rubric` and `new-seam`; after `policy.py lists
  --write` neither key is in `unsummarised-keys.txt`; and after `python
  tools/playbook/render_playbook.py --reference`, `grep -n '^## .decisions.major.' help/reference/policy.md`
  prints one heading, and the same for `reuse.propose`.
  Red when: a row lacks `summary` or `usage`, or the help page lists a key only by name.
- **AC13** — When the routing step has committed, every id the routing record lists as moved is
  absent from `python decision_rubric.py rows` and present in the new archive file under
  `memory/archive/`, and `python tools/memory-tree/row_grammar.py --decisions`
  prints the row `TOOL-dLinkedLibrary-1 · log · decides=record-kind.decision,` and its commit.
  Red when: a moved id stays live, an archived row's bytes differ from its live bytes at the step's
  base, or the pointer row carries no graded target.
- **AC14** — When `grep -o 'reuse_entries.py\|decision_rubric.py' tools/memory-tree/check-verdict-epoch.sh`
  runs at this unit's tip, it prints both names from the `DELEGATES=` line.
  Red when: either module `gen_build_index.py` imports is missing from the list.

## 7. Gates

`memory hygiene` · `build-index selftest` · `tier2-review self-test` · `policy fixtures` · `policy check` · `kit/dogfood doc parity` · `recall floor` · `recall floor arms` · `playbook render wiring` · `playbook parity` · `charter size` · `lexicon naming predicates` · `spec tokens (a spec's own names resolve)` · `playbook render selftest` · `branch-guard self-test` · `record-kinds` · `verdict epoch (kit version dates the engine)` · `core practices conformance` · `instruction render (one renderer of record)` · `help reference pages`

Derived from the spec-tokens checker's legs-for verb over Files touched at ded0de967, whose narrow
guards trip six of these; the rest grade this unit's own changes (S4, S7, S9, S11, S12, S14).

New arm: tools/memory-tree/gen_build_index.py · covers AC1 AC2 AC3 AC4 AC5 AC6 AC7 AC8 · the `--selftest` arm running both modules' `--fixture` cases, its failing case the `accept-unproven` plant writing a part · none

## 8. Open questions

- **F1 — How does a reuse entry beside its dossier become a unit the instruction layer reads?**
  Options: (a) an ask to dOrderedCharter that `read_manifests` list every `*.reuse.toml` part under
  `memory/map/features/` and `memory/map/conventions/` as an overlay part, that `instructions_edit.py
  add --manifest` take a part's path, and that the schema check admit the `reuse` table on a row whose
  tag opens `unit.reuse.`; (b) the unit row in the overlay `.governance/instructions.toml` and only
  the facts beside the dossier; (c) a writer of this unit's own that writes the part after its own
  proof test. RESOLVED (agent, 2026-10-26, delegated): (a), rung 3, the most feature-rich survivor:
  (b) puts the unit away from its dossier, failing the clause's "beside their dossiers" (veto 1), and
  (c) is a second door beside `instructions.edit` and a copy of its proof (veto 3, and `[core]`). The
  ask, for dOrderedCharter's `BACKLOG.md`: accept `python instructions_edit.py add --manifest
  memory/map/features/<f>.reuse.toml` writes a part whose row `instruction_units.py schema` passes and
  `derive_unit_selection` selects, seen on a fixture part. widens: none · relaxes: none
- **F2 — Where does a routed row go?** Options: (a) rotated byte-identical into an archive with one
  pointer row naming the archive and the routing record; (b) a pointer row per routed row; (c) the row
  left in place with a status. RESOLVED (agent, 2026-10-26, delegated): (a), rung 1: layer-memory
  point 2 says a row "leaves only by the existing rotation" and "a routed row is superseded by a
  pointer row"; (b) needs an id per pointer in a family minted per unit, and (c) edits a landed row,
  which the log's rule refuses ("a landed row is never edited", the head of `memory/DECISIONS.md`).
  widens: none · relaxes: none
- **F3 — How is the `[records]` rule reworded?** Options: (a) the layer's point 4 folded into the one
  rule; (b) a second rule for reuse entries. RESOLVED (agent, 2026-10-26, delegated): (a), rung 3:
  one rule keeps one fact in one place and adds about 60 bytes to `AGENTS.md` (16,732 bytes against
  its 20,480 ceiling, PLAY-aOrientedCast-3); a governance-carrier change the clause names, lifted by
  the README's grant.
  grants: PLAY-dClosedLoop-3 the `[records]` rule reworded · widens: none · relaxes: none
- **F4 — Which population do the raters route?** Options: (a) every live row at the routing's base,
  213 at `82a392696` (PINNED), 258 at `ded0de967` (DERIVED: S5's selector, `derive_row_re`);
  (b) the clause's 200, the first 200 rows. RESOLVED (agent, 2026-10-26,
  delegated): (a), rung 3: (b) leaves 13 rows unrouted with no rule for them, and the clause's "today's
  200" names the live population at the time it was written; the departure is recorded as deviation
  11. widens: none · relaxes: none
- **F5 — How does the `decision` row land, now that the factory refuses a `rows` row?** S9 assumed
  `record_kinds.py new` would write the row and a second verb its other columns. As built,
  `tools/memory-tree/record_kinds.py#add_record_kind` is the one verb and refuses every `--form`
  outside `fields`, `fence` and `generated`. Options: (a) the row is appended by hand to
  `tools/memory-tree/record-kinds.toml` in the registry's column order, form `rows`, and
  `python record_kinds.py --write` re-renders the HYGIENE view from it; (b) `NEW_FORMS` gains `rows`
  as a scope item of this unit, with `tools/memory-tree/record_kinds.py` under Files touched and a
  plant for the new arm, and S9's call then runs with the landed flags. Recommendation: (a). Every
  `rows` row the registry holds at HEAD was written by hand, and (b) builds a factory arm for one row
  (`[yagni]`). Under either option AC9's observation is unchanged. RESOLVED (agent, 2026-12-04, delegated): (a). options: (a) > (b) · pick: (a) · admitted-by: principle.p18 · widens: none · relaxes: none
- **F6 — Who routes the live log, and when?** Rev-6's §4 "Migration" ran the routing "in this unit's
  pass", yet every criterion was a fixture. A pass runs no gate beyond its role's allowlist and
  returns what it needs to the main loop (the build method's M6); the builder's ceiling holds no
  agent tool and writes product in `ROUTED_PATHS` only, which `memory/` is outside
  (`.claude/agents/gov-builder.md`, its Ceiling), and the raters' role, `gov-researcher`, writes nothing. Options: (a) the
  build pass lands the tooling, and the main loop runs the routing step of §4 "Migration" over the
  live log before the unit closes, dispatching the raters in the `twin` shape and committing their
  labels records, the routing record, the archive and the pointer row, observed by AC13; (b) the
  unit closes on its fixtures, and the live routing is asked of a later unit; (c) the builder routes
  the log inside its own pass. Recommendation: (a). (b) closes a unit whose Goal, "the log keeps
  major product decisions only", has not happened, which `[verify]` refuses; (c) puts two agent
  dispatches and a record write inside a role that holds neither. RESOLVED (agent, 2026-12-05, delegated): (a). options: (a) > (b) > (c) · pick: (a) · admitted-by: principle.p18 · widens: none · relaxes: none
- **F7 — How does AC8's plant reach `route`?** S8 refuses `route` unless `agree` passes, and S5
  sets the pass at kappa 0.8 (PINNED: S5, layer-memory point 3). Rev-7's six-row plant, five rows agreed and one
  split, scores at most 0.7778 for every ordered pair of `CLASSES` on the split row (DERIVED: §4 "The agreement"'s formula over all 30 pairs, the same arithmetic that gives AC5's 0.636),
  so the plant could only see `route` refused (the divergence brief's D1). Options: (a) the plant
  carries more agreed rows, so one split stays above the threshold; (b) the split row leaves AC8's
  plant, covered by `ratifies` and `owner-only` instead; (c) `route` settles a `revise` run's split
  rows as `awaiting the owner`, which drops S6's "No row moves until `agree` prints `pass`".
  Recommendation: (a). It keeps every observation AC8 names, a split row staying in the log among
  them, and moves neither S6 nor S8; (b) moves the split-row red case onto AC7, whose plants AC7
  states over an agreed `major` row only, leaving it unobserved; (c) moves rows on a run whose
  raters did not reach layer-memory point 3's agreement, against S6 as written (veto 1). The pick
  adds four agreed `major` rows, which stay, and AC8 states its kappa, 0.821 (DERIVED: AC8's line).
  S6 is unchanged. RESOLVED (agent, 2026-12-05, delegated): (a). options: (a) > (b) > (c) · pick: (a) · admitted-by: principle.p18 · widens: none · relaxes: none
- **F8 — What does live `propose` do while F1's ask is open?** `tools/playbook/instructions_edit.py#read_target`
  refuses a `--manifest` naming no kit id or `overlay`, and `read_manifests` lists no reuse part
  until F1's ask lands: the build pass ran `instructions_edit.py propose add --manifest
  memory/map/features/x.reuse.toml …` at `74a659c33` and it printed `refused · --manifest … names no
  kit` and exited 2 (the divergence brief's D2). Rev-7 said only that `accept` refuses. Options:
  (a) `propose` refuses naming F1's ask and writes no record; (b) `propose` writes the record
  without an apply command. Recommendation: (a). A record under (b) holds a part no
  instruction-layer check has read and no command `accept` can run, so each such record is
  re-proposed once the ask lands, one follow-up per record, and S3's rule that a record holds the
  apply command `propose` printed breaks; under (a) the one follow-up is F1's ask itself. AC3's
  stub-driven cases stand under either. S3, §3 Edges, §4 "Rollout" and §5 state it alike.
  RESOLVED (agent, 2026-12-05, delegated): (a). options: (a) > (b) · pick: (a) · admitted-by: principle.p18 · widens: none · relaxes: none

## 9. Revision log

- rev-1 · 2026-10-26 · initial draft, from the packet's Items 1, layer-memory `[decisions]`,
  layer-library LB-2, LB-3, `[reuse-proposal]` and `[log]`, PLAY-dOrderedCharter-9, -15 and -20,
  TOOL-dDeclaredLoop-30 and -31, and scout A's row 1.
- rev-2 · 2026-10-26 · §3 · the Edges block gains the bullets mirroring TOOL-dLinkedLibrary-38, TOOL-dLinkedLibrary-52, promoted from the round-1 spec audit of the 25 unit specs; nothing else moved.
- rev-3 · 2026-10-27 · §3 · the Edges block gains the bullets mirroring TOOL-dLinkedLibrary-59, TOOL-dLinkedLibrary-60, TOOL-dLinkedLibrary-64, promoted from the spec audit of units 37 to 53; nothing else moved.
- rev-4 · 2026-10-28 · §2 S3, S4, S7, S9, S12 · §3 Edges · §6 AC4, AC9 · §10 · re-grounded on the parents at `1a61f21a2` per the cross-check record `2026-10-28-build-TOOL-dLinkedLibrary-1-parents-crosscheck.md`, rows 1, 4 and 5: the `decision` row's call spells its purpose and every column; the proposal record serves `log`; both keys are read through the memory-tree policy adapter, the fixture's policy committed.
- rev-5 · 2026-11-05 · §2 S9 · the cite of TOOL-dTotalRecall-1's verb taking no flag for the other columns names its section, `TOOL-dTotalRecall-1 S9`, not `:101-102`, which that spec's rev-5 moved onto its S8; cross-check row 3, no design change, by the brief prompts/2026-11-05-prompt-TOOL-dLinkedLibrary-1-parents-reground.md
- rev-6 · 2026-12-03 · §2 S3, S4, S9 · §3 Edges · §4 Files touched · §7 · §8 F5 added, open · §10 · the leg line gains `playbook render selftest` and `branch-guard self-test`, whose guards two Files touched paths trip; the policy read is cited as `tools/memory-tree/tree_lib.py#read_policy_value` with its `LookupError` fallback; the proposal record's head names its `Caused-by` line; S9 states the factory as built and the `not-records` entry it deletes, and how a `rows` row lands is the open fork F5, by the brief 2026-12-03-prompt-TOOL-dLinkedLibrary-1-reground-brief and the record 2026-12-03-build-TOOL-dLinkedLibrary-1-asbuilt-crosscheck, rows 1, 2 and 3.
- rev-7 · 2026-12-05 · §1 · §2 S1 to S13, S14 added · §3 Edges · §4 · §5 · §6 AC8 to AC12, AC13 and AC14 added · §7 · §8 F2, F4, F6 added · §10 · by the brief 2026-12-05-prompt-TOOL-dLinkedLibrary-1-revision-brief: K1, S9 the hand-appended row F5 chose, the `not-records` entry deleted, `--write` re-rendering, AC9 re-read; K2, no kit version moves; K3, every bare line citation re-cited; K4, S14's `DELEGATES`, S2 and S12 beside units 13 and 6, the `· decides=` segment, the full-tag anchors, the live count re-derived by `derive_row_re`, since `parse_row` selects no log row; K5, the routing step and its raters (F6), AC13, and the selftest's cost; and, re-read at HEAD, the `[records]` rule's home in `tools/playbook/practices.toml` under `PRACTICE_LINE_MAX`, and the policy help page.
- rev-8 · 2026-12-05 · §2 S3, S12 · §3 Edges · §4 Rollout, Files touched · §5 · §6 AC8 · §8 F7, F8 added · by the brief 2026-12-05-prompt-TOOL-dLinkedLibrary-1-divergence-brief, after the build pass of workflow run `wf_17446d1f-3b0` at `74a659c33` returned a divergence: D1, AC8's plant restated over ten rows whose kappa reaches `pass` (F7), S12's `route` cases labelled to pass; D2, live `propose` and `accept` refuse naming F1's ask and write nothing, stated alike in S3, §3 Edges, §4 Rollout and §5 (F8); D3, `memory/guides/SESSION-KICKOFF.md` under Files touched for its manifest re-stamp.

## 10. Reuse audit

The seams extended are PLAY-dOrderedCharter-9 S1's unit row and -15 S2's `propose` and `add`, which an
entry is a row of and is written through; `tools/memory-tree/row_grammar.py#derive_row_re`, the one
row regex, for the rows; the log's existing rotation and its note, which check 10 and check 24 already
grade; TOOL-dDeclaredLoop-30's `budget.py draw` and -31's `--exhausted` for the re-run;
TOOL-dTotalRecall-1 S9's registry, which S9's row joins by hand; the fixture and verdict seams units
13 and 6 landed in `gen_build_index.py` (`run_fixture`, `PLANTS`, a VERDICT block in `cmd_check`);
and the memory-tree kit's one policy read, `tools/memory-tree/tree_lib.py#read_policy_value`
(TOOL-aNimbleMend-8), the policy kit's `get` reached by subprocess. `python tools/codebase-map/reuse_lookup.py
"split decision log rows into major decisions and reuse entries rated by two raters with agreement"`
ranked test helpers first (`rows` with fan-in 128, `row` 123) and then `extract_row` and
`read_catalogue_row`; none rates or routes a row, and `git grep -i kappa` over `tools/` finds no
agreement measure, so no existing seam fits the rubric or the agreement and S5 adds them. Scout A
stated that no rule governs the map root's files (its disagreement 6, after layer-memory point 1,
"since check 3 keeps the map root to its four files"): source disagrees, since check 3's map arm
admits six names (DERIVED: its case line, quoted in S10), so S10 admits the folder. Its "today's 200
rows" is 258 at `ded0de967` (DERIVED, S5's selector).

Recall terms used: `python tools/memory-recall/query.py "how are decision rows split into major decisions and reuse entries" --terms "decision log major decisions reuse entry kappa raters rubric routing records rule decisions.major reuse.propose"`
