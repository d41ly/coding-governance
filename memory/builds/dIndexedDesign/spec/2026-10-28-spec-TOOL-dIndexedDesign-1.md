# TOOL-dIndexedDesign-1 — the Design-to-Build hand-off as `design.handoff` says

**Status:** CLOSED · rev-10 · 2026-12-26 · node d · Tier-2 · base 04fefcde · streams tooling · order 4 · advances TOOL-dIndexedDesign-17

**Carries:** cl-dClosedLoop-0383@77f2882f whole
**Carries:** node:item.design.ready
**Carries:** node:item.design.exit
**Carries:** node:policy-key.design.handoff

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-10-28-build-TOOL-dIndexedDesign-1-agent-ledger.md](../build/2026-10-28-build-TOOL-dIndexedDesign-1-agent-ledger.md) | log | TOOL-dIndexedDesign-2 TOOL-dIndexedDesign-3 TOOL-dIndexedDesign-4 TOOL-dIndexedDesign-5 TOOL-dIndexedDesign-6 TOOL-dIndexedDesign-7 TOOL-dIndexedDesign-8 TOOL-dIndexedDesign-9 TOOL-dIndexedDesign-10 TOOL-dIndexedDesign-11 TOOL-dIndexedDesign-12 TOOL-dIndexedDesign-13 TOOL-dIndexedDesign-14 TOOL-dIndexedDesign-15 TOOL-dIndexedDesign-16 TOOL-dIndexedDesign-20 TOOL-dIndexedDesign-31 TOOL-dIndexedDesign-32 TOOL-dIndexedDesign-33 TOOL-dIndexedDesign-34 TOOL-dIndexedDesign-35 TOOL-dIndexedDesign-36 TOOL-dIndexedDesign-37 TOOL-dIndexedDesign-38 TOOL-dIndexedDesign-39 TOOL-dIndexedDesign-40 TOOL-dIndexedDesign-41 TOOL-dIndexedDesign-42 TOOL-dIndexedDesign-43 TOOL-dIndexedDesign-44 TOOL-dIndexedDesign-45 TOOL-dIndexedDesign-46 TOOL-dIndexedDesign-47 TOOL-dIndexedDesign-48 TOOL-dIndexedDesign-49 TOOL-dIndexedDesign-50 TOOL-dIndexedDesign-51 TOOL-dIndexedDesign-52 TOOL-dIndexedDesign-53 |
| [2026-10-28-build-TOOL-dIndexedDesign-1-departures-spec.md](../build/2026-10-28-build-TOOL-dIndexedDesign-1-departures-spec.md) | journal | — |
| [2026-10-28-build-TOOL-dIndexedDesign-1-deviation-11.md](../build/2026-10-28-build-TOOL-dIndexedDesign-1-deviation-11.md) | deviation | — |
| [2026-10-28-build-TOOL-dIndexedDesign-1-deviation-12.md](../build/2026-10-28-build-TOOL-dIndexedDesign-1-deviation-12.md) | deviation | — |
| [2026-10-28-build-TOOL-dIndexedDesign-1-fix-return.md](../build/2026-10-28-build-TOOL-dIndexedDesign-1-fix-return.md) | research | TOOL-dIndexedDesign-2 TOOL-dIndexedDesign-3 TOOL-dIndexedDesign-8 TOOL-dIndexedDesign-9 TOOL-dIndexedDesign-11 TOOL-dIndexedDesign-12 TOOL-dIndexedDesign-13 TOOL-dIndexedDesign-15 TOOL-dIndexedDesign-16 TOOL-dIndexedDesign-20 |
| [2026-10-28-build-TOOL-dIndexedDesign-1-reuse-scout-a.md](../build/2026-10-28-build-TOOL-dIndexedDesign-1-reuse-scout-a.md) | research | TOOL-dIndexedDesign-2 TOOL-dIndexedDesign-3 TOOL-dIndexedDesign-6 TOOL-dIndexedDesign-16 |
| [2026-10-28-build-TOOL-dIndexedDesign-1-reuse-scout-b.md](../build/2026-10-28-build-TOOL-dIndexedDesign-1-reuse-scout-b.md) | research | TOOL-dIndexedDesign-4 TOOL-dIndexedDesign-5 TOOL-dIndexedDesign-13 TOOL-dIndexedDesign-14 |
| [2026-10-28-build-TOOL-dIndexedDesign-1-reuse-scout-c.md](../build/2026-10-28-build-TOOL-dIndexedDesign-1-reuse-scout-c.md) | research | TOOL-dIndexedDesign-7 TOOL-dIndexedDesign-8 TOOL-dIndexedDesign-9 TOOL-dIndexedDesign-12 |
| [2026-10-28-build-TOOL-dIndexedDesign-1-reuse-scout-d.md](../build/2026-10-28-build-TOOL-dIndexedDesign-1-reuse-scout-d.md) | research | TOOL-dIndexedDesign-10 TOOL-dIndexedDesign-11 TOOL-dIndexedDesign-15 |
| [2026-10-28-build-TOOL-dIndexedDesign-1-spec-stage-returns.md](../build/2026-10-28-build-TOOL-dIndexedDesign-1-spec-stage-returns.md) | research | TOOL-dIndexedDesign-2 TOOL-dIndexedDesign-3 TOOL-dIndexedDesign-4 TOOL-dIndexedDesign-5 TOOL-dIndexedDesign-6 TOOL-dIndexedDesign-7 TOOL-dIndexedDesign-8 TOOL-dIndexedDesign-9 TOOL-dIndexedDesign-10 TOOL-dIndexedDesign-11 TOOL-dIndexedDesign-12 TOOL-dIndexedDesign-13 TOOL-dIndexedDesign-14 TOOL-dIndexedDesign-15 TOOL-dIndexedDesign-16 |
| [2026-11-05-build-TOOL-dIndexedDesign-1-crosscheck-returns.md](../build/2026-11-05-build-TOOL-dIndexedDesign-1-crosscheck-returns.md) | research | TOOL-dIndexedDesign-2 TOOL-dIndexedDesign-5 TOOL-dIndexedDesign-8 TOOL-dIndexedDesign-9 TOOL-dIndexedDesign-10 TOOL-dIndexedDesign-11 TOOL-dIndexedDesign-13 TOOL-dIndexedDesign-14 TOOL-dIndexedDesign-16 TOOL-dIndexedDesign-20 TOOL-dIndexedDesign-32 TOOL-dIndexedDesign-38 TOOL-dIndexedDesign-46 |
| [2026-11-05-build-TOOL-dIndexedDesign-1-deviation-13.md](../build/2026-11-05-build-TOOL-dIndexedDesign-1-deviation-13.md) | deviation | — |
| [2026-11-05-build-TOOL-dIndexedDesign-1-parents-crosscheck.md](../build/2026-11-05-build-TOOL-dIndexedDesign-1-parents-crosscheck.md) | research | TOOL-dIndexedDesign-2 TOOL-dIndexedDesign-5 TOOL-dIndexedDesign-8 TOOL-dIndexedDesign-9 TOOL-dIndexedDesign-10 TOOL-dIndexedDesign-11 TOOL-dIndexedDesign-13 TOOL-dIndexedDesign-14 TOOL-dIndexedDesign-16 TOOL-dIndexedDesign-20 TOOL-dIndexedDesign-32 TOOL-dIndexedDesign-34 TOOL-dIndexedDesign-38 TOOL-dIndexedDesign-46 TOOL-dIndexedDesign-52 |
| [2026-11-05-build-TOOL-dIndexedDesign-1-reground-returns.md](../build/2026-11-05-build-TOOL-dIndexedDesign-1-reground-returns.md) | research | TOOL-dIndexedDesign-2 TOOL-dIndexedDesign-5 TOOL-dIndexedDesign-8 TOOL-dIndexedDesign-9 TOOL-dIndexedDesign-10 TOOL-dIndexedDesign-11 TOOL-dIndexedDesign-13 TOOL-dIndexedDesign-14 TOOL-dIndexedDesign-20 TOOL-dIndexedDesign-32 TOOL-dIndexedDesign-34 TOOL-dIndexedDesign-38 TOOL-dIndexedDesign-46 TOOL-dIndexedDesign-52 |
| [2026-12-04-build-TOOL-dIndexedDesign-1-askfold.md](../build/2026-12-04-build-TOOL-dIndexedDesign-1-askfold.md) | research | — |
| [2026-12-26-build-TOOL-dIndexedDesign-1-1-acceptance-ledger.md](../build/2026-12-26-build-TOOL-dIndexedDesign-1-1-acceptance-ledger.md) | log | — |
| [2026-12-26-build-TOOL-dIndexedDesign-1-deviation-541.md](../build/2026-12-26-build-TOOL-dIndexedDesign-1-deviation-541.md) | deviation | — |
| [2026-12-26-build-TOOL-dIndexedDesign-1-deviation-542.md](../build/2026-12-26-build-TOOL-dIndexedDesign-1-deviation-542.md) | deviation | — |
| [2026-12-26-build-TOOL-dIndexedDesign-1-deviation-543.md](../build/2026-12-26-build-TOOL-dIndexedDesign-1-deviation-543.md) | deviation | — |
| [2026-12-26-build-TOOL-dIndexedDesign-1-deviation-544.md](../build/2026-12-26-build-TOOL-dIndexedDesign-1-deviation-544.md) | deviation | — |
| [2026-12-26-build-TOOL-dIndexedDesign-1-forked-units.md](../build/2026-12-26-build-TOOL-dIndexedDesign-1-forked-units.md) | research | — |
| [2026-12-26-build-TOOL-dIndexedDesign-1-red-fix-1.md](../build/2026-12-26-build-TOOL-dIndexedDesign-1-red-fix-1.md) | red-fix | — |
| [2026-12-26-build-TOOL-dIndexedDesign-1-reground.md](../build/2026-12-26-build-TOOL-dIndexedDesign-1-reground.md) | journal | — |
| [2026-12-26-build-TOOL-dIndexedDesign-1-role-metrics.tsv](../build/2026-12-26-build-TOOL-dIndexedDesign-1-role-metrics.tsv) | log | TOOL-dIndexedDesign-2 TOOL-dIndexedDesign-3 TOOL-dIndexedDesign-4 TOOL-dIndexedDesign-5 TOOL-dIndexedDesign-6 TOOL-dIndexedDesign-7 TOOL-dIndexedDesign-8 TOOL-dIndexedDesign-9 TOOL-dIndexedDesign-10 TOOL-dIndexedDesign-11 TOOL-dIndexedDesign-12 TOOL-dIndexedDesign-13 TOOL-dIndexedDesign-14 TOOL-dIndexedDesign-15 TOOL-dIndexedDesign-16 TOOL-dIndexedDesign-20 TOOL-dIndexedDesign-31 TOOL-dIndexedDesign-32 TOOL-dIndexedDesign-33 TOOL-dIndexedDesign-34 TOOL-dIndexedDesign-35 TOOL-dIndexedDesign-36 TOOL-dIndexedDesign-37 TOOL-dIndexedDesign-38 TOOL-dIndexedDesign-39 TOOL-dIndexedDesign-40 TOOL-dIndexedDesign-41 TOOL-dIndexedDesign-42 TOOL-dIndexedDesign-43 TOOL-dIndexedDesign-44 TOOL-dIndexedDesign-45 TOOL-dIndexedDesign-46 TOOL-dIndexedDesign-47 TOOL-dIndexedDesign-48 TOOL-dIndexedDesign-49 TOOL-dIndexedDesign-50 TOOL-dIndexedDesign-51 TOOL-dIndexedDesign-52 TOOL-dIndexedDesign-53 |
| [2026-12-26-build-TOOL-dIndexedDesign-1-widen-8.md](../build/2026-12-26-build-TOOL-dIndexedDesign-1-widen-8.md) | widen | — |
| [2026-12-27-build-TOOL-dIndexedDesign-1-departures-build.md](../build/2026-12-27-build-TOOL-dIndexedDesign-1-departures-build.md) | journal | — |
| [2026-12-27-build-TOOL-dIndexedDesign-1-flake-1.md](../build/2026-12-27-build-TOOL-dIndexedDesign-1-flake-1.md) | flake | — |
| [2026-12-27-build-TOOL-dIndexedDesign-1-leg-tail-1.md](../build/2026-12-27-build-TOOL-dIndexedDesign-1-leg-tail-1.md) | leg-tail | — |
| [2026-12-27-build-TOOL-dIndexedDesign-1-leg-tail-2.md](../build/2026-12-27-build-TOOL-dIndexedDesign-1-leg-tail-2.md) | leg-tail | — |
| [2026-12-27-build-TOOL-dIndexedDesign-1-leg-tail-3.md](../build/2026-12-27-build-TOOL-dIndexedDesign-1-leg-tail-3.md) | leg-tail | — |
| [2026-12-27-build-TOOL-dIndexedDesign-1-leg-tail-4.md](../build/2026-12-27-build-TOOL-dIndexedDesign-1-leg-tail-4.md) | leg-tail | — |
| [2026-12-27-build-TOOL-dIndexedDesign-1-leg-tail-5.md](../build/2026-12-27-build-TOOL-dIndexedDesign-1-leg-tail-5.md) | leg-tail | — |
| [2026-12-27-build-TOOL-dIndexedDesign-1-leg-tail-6.md](../build/2026-12-27-build-TOOL-dIndexedDesign-1-leg-tail-6.md) | leg-tail | — |
| [2026-12-27-build-TOOL-dIndexedDesign-1-leg-tail-7.md](../build/2026-12-27-build-TOOL-dIndexedDesign-1-leg-tail-7.md) | leg-tail | — |
| [2026-12-27-build-TOOL-dIndexedDesign-1-seen-red.md](../build/2026-12-27-build-TOOL-dIndexedDesign-1-seen-red.md) | journal | — |
| [2026-12-27-build-TOOL-dIndexedDesign-1-widen-41.md](../build/2026-12-27-build-TOOL-dIndexedDesign-1-widen-41.md) | widen | — |
| [2026-12-28-build-TOOL-dIndexedDesign-1-departures-build.md](../build/2026-12-28-build-TOOL-dIndexedDesign-1-departures-build.md) | journal | — |
| [2026-12-28-build-TOOL-dIndexedDesign-1-flake-2.md](../build/2026-12-28-build-TOOL-dIndexedDesign-1-flake-2.md) | flake | — |
| [2026-12-28-build-TOOL-dIndexedDesign-1-runlog-5d8f444b.md](../build/2026-12-28-build-TOOL-dIndexedDesign-1-runlog-5d8f444b.md) | log | TOOL-dIndexedDesign-2 TOOL-dIndexedDesign-3 TOOL-dIndexedDesign-4 TOOL-dIndexedDesign-5 TOOL-dIndexedDesign-6 TOOL-dIndexedDesign-7 TOOL-dIndexedDesign-8 TOOL-dIndexedDesign-9 TOOL-dIndexedDesign-10 TOOL-dIndexedDesign-11 TOOL-dIndexedDesign-12 TOOL-dIndexedDesign-13 TOOL-dIndexedDesign-14 TOOL-dIndexedDesign-15 TOOL-dIndexedDesign-16 TOOL-dIndexedDesign-20 TOOL-dIndexedDesign-31 TOOL-dIndexedDesign-32 TOOL-dIndexedDesign-33 TOOL-dIndexedDesign-34 TOOL-dIndexedDesign-36 TOOL-dIndexedDesign-37 TOOL-dIndexedDesign-38 TOOL-dIndexedDesign-40 TOOL-dIndexedDesign-41 TOOL-dIndexedDesign-42 TOOL-dIndexedDesign-43 TOOL-dIndexedDesign-45 TOOL-dIndexedDesign-46 TOOL-dIndexedDesign-47 TOOL-dIndexedDesign-48 TOOL-dIndexedDesign-49 TOOL-dIndexedDesign-51 TOOL-dIndexedDesign-52 TOOL-dIndexedDesign-53 |
| [2026-12-28-build-TOOL-dIndexedDesign-1-widen-44.md](../build/2026-12-28-build-TOOL-dIndexedDesign-1-widen-44.md) | widen | — |
| [2026-10-28-prompt-TOOL-dIndexedDesign-1-1-reuse-scout.md](../prompts/2026-10-28-prompt-TOOL-dIndexedDesign-1-1-reuse-scout.md) | journal | — |
| [2026-10-28-prompt-TOOL-dIndexedDesign-1-2-reuse-scout.md](../prompts/2026-10-28-prompt-TOOL-dIndexedDesign-1-2-reuse-scout.md) | journal | — |
| [2026-10-28-prompt-TOOL-dIndexedDesign-1-3-reuse-scout.md](../prompts/2026-10-28-prompt-TOOL-dIndexedDesign-1-3-reuse-scout.md) | journal | — |
| [2026-10-28-prompt-TOOL-dIndexedDesign-1-4-reuse-scout.md](../prompts/2026-10-28-prompt-TOOL-dIndexedDesign-1-4-reuse-scout.md) | journal | — |
| [2026-10-28-prompt-TOOL-dIndexedDesign-1-5-spec-writer.md](../prompts/2026-10-28-prompt-TOOL-dIndexedDesign-1-5-spec-writer.md) | journal | — |
| [2026-10-28-prompt-TOOL-dIndexedDesign-1-fix-brief.md](../prompts/2026-10-28-prompt-TOOL-dIndexedDesign-1-fix-brief.md) | research | TOOL-dIndexedDesign-2 TOOL-dIndexedDesign-3 TOOL-dIndexedDesign-8 TOOL-dIndexedDesign-9 TOOL-dIndexedDesign-11 TOOL-dIndexedDesign-12 TOOL-dIndexedDesign-13 TOOL-dIndexedDesign-15 TOOL-dIndexedDesign-16 TOOL-dIndexedDesign-20 |
| [2026-10-28-prompt-TOOL-dIndexedDesign-1-owner-stop-chain.md](../prompts/2026-10-28-prompt-TOOL-dIndexedDesign-1-owner-stop-chain.md) | research | — |
| [2026-10-28-prompt-TOOL-dIndexedDesign-1-spec-brief.md](../prompts/2026-10-28-prompt-TOOL-dIndexedDesign-1-spec-brief.md) | research | TOOL-dIndexedDesign-2 TOOL-dIndexedDesign-3 TOOL-dIndexedDesign-4 TOOL-dIndexedDesign-5 TOOL-dIndexedDesign-6 TOOL-dIndexedDesign-7 TOOL-dIndexedDesign-8 TOOL-dIndexedDesign-9 TOOL-dIndexedDesign-10 TOOL-dIndexedDesign-11 TOOL-dIndexedDesign-12 TOOL-dIndexedDesign-13 TOOL-dIndexedDesign-14 TOOL-dIndexedDesign-15 TOOL-dIndexedDesign-16 |
| [2026-11-05-prompt-TOOL-dIndexedDesign-1-1-spec-reviewer.md](../prompts/2026-11-05-prompt-TOOL-dIndexedDesign-1-1-spec-reviewer.md) | journal | — |
| [2026-11-05-prompt-TOOL-dIndexedDesign-1-parents-crosscheck.md](../prompts/2026-11-05-prompt-TOOL-dIndexedDesign-1-parents-crosscheck.md) | research | TOOL-dIndexedDesign-2 TOOL-dIndexedDesign-3 TOOL-dIndexedDesign-4 TOOL-dIndexedDesign-5 TOOL-dIndexedDesign-7 TOOL-dIndexedDesign-8 TOOL-dIndexedDesign-9 TOOL-dIndexedDesign-10 TOOL-dIndexedDesign-11 TOOL-dIndexedDesign-12 TOOL-dIndexedDesign-13 TOOL-dIndexedDesign-14 TOOL-dIndexedDesign-15 TOOL-dIndexedDesign-16 TOOL-dIndexedDesign-20 TOOL-dIndexedDesign-31 TOOL-dIndexedDesign-32 TOOL-dIndexedDesign-33 TOOL-dIndexedDesign-34 TOOL-dIndexedDesign-38 TOOL-dIndexedDesign-46 |
| [2026-11-05-prompt-TOOL-dIndexedDesign-1-parents-reground-followup.md](../prompts/2026-11-05-prompt-TOOL-dIndexedDesign-1-parents-reground-followup.md) | research | TOOL-dIndexedDesign-8 TOOL-dIndexedDesign-10 TOOL-dIndexedDesign-11 TOOL-dIndexedDesign-13 |
| [2026-11-05-prompt-TOOL-dIndexedDesign-1-parents-reground.md](../prompts/2026-11-05-prompt-TOOL-dIndexedDesign-1-parents-reground.md) | research | TOOL-dIndexedDesign-2 TOOL-dIndexedDesign-5 TOOL-dIndexedDesign-8 TOOL-dIndexedDesign-9 TOOL-dIndexedDesign-10 TOOL-dIndexedDesign-11 TOOL-dIndexedDesign-13 TOOL-dIndexedDesign-14 TOOL-dIndexedDesign-20 TOOL-dIndexedDesign-32 TOOL-dIndexedDesign-34 TOOL-dIndexedDesign-38 TOOL-dIndexedDesign-46 TOOL-dIndexedDesign-52 |
| [2026-12-03-prompt-TOOL-dIndexedDesign-1-1-prompt-writer.md](../prompts/2026-12-03-prompt-TOOL-dIndexedDesign-1-1-prompt-writer.md) | log | — |
| [2026-12-03-prompt-TOOL-dIndexedDesign-1-2-spec-writer.md](../prompts/2026-12-03-prompt-TOOL-dIndexedDesign-1-2-spec-writer.md) | log | — |
| [2026-12-03-prompt-TOOL-dIndexedDesign-1-spec-tokens-brief.md](../prompts/2026-12-03-prompt-TOOL-dIndexedDesign-1-spec-tokens-brief.md) | journal | — |
| [2026-12-04-prompt-TOOL-dIndexedDesign-1-1-prompt-writer.md](../prompts/2026-12-04-prompt-TOOL-dIndexedDesign-1-1-prompt-writer.md) | log | — |
| [2026-12-04-prompt-TOOL-dIndexedDesign-1-2-spec-writer.md](../prompts/2026-12-04-prompt-TOOL-dIndexedDesign-1-2-spec-writer.md) | log | — |
| [2026-12-04-prompt-TOOL-dIndexedDesign-1-askfold-brief.md](../prompts/2026-12-04-prompt-TOOL-dIndexedDesign-1-askfold-brief.md) | journal | — |
| [2026-12-26-prompt-TOOL-dIndexedDesign-1-1-prompt-writer.md](../prompts/2026-12-26-prompt-TOOL-dIndexedDesign-1-1-prompt-writer.md) | log | — |
| [2026-12-26-prompt-TOOL-dIndexedDesign-1-2-orienter.md](../prompts/2026-12-26-prompt-TOOL-dIndexedDesign-1-2-orienter.md) | log | — |
| [2026-12-26-prompt-TOOL-dIndexedDesign-1-3-prompt-writer.md](../prompts/2026-12-26-prompt-TOOL-dIndexedDesign-1-3-prompt-writer.md) | log | — |
| [2026-12-26-prompt-TOOL-dIndexedDesign-1-4-spec-writer.md](../prompts/2026-12-26-prompt-TOOL-dIndexedDesign-1-4-spec-writer.md) | log | — |
| [2026-12-26-prompt-TOOL-dIndexedDesign-1-build-brief.md](../prompts/2026-12-26-prompt-TOOL-dIndexedDesign-1-build-brief.md) | research | — |
| [2026-12-26-prompt-TOOL-dIndexedDesign-1-fold.md](../prompts/2026-12-26-prompt-TOOL-dIndexedDesign-1-fold.md) | research | — |
| [2026-12-26-prompt-TOOL-dIndexedDesign-1-reground-brief.md](../prompts/2026-12-26-prompt-TOOL-dIndexedDesign-1-reground-brief.md) | journal | — |
| [2026-10-28-review-TOOL-dIndexedDesign-9-spec-audit-round1.md](../reviews/2026-10-28-review-TOOL-dIndexedDesign-9-spec-audit-round1.md) | spec-audit | TOOL-dIndexedDesign-9 TOOL-dIndexedDesign-12 TOOL-dIndexedDesign-16 TOOL-dIndexedDesign-7 TOOL-dIndexedDesign-2 TOOL-dIndexedDesign-6 TOOL-dIndexedDesign-8 TOOL-dIndexedDesign-13 TOOL-dIndexedDesign-20 TOOL-dIndexedDesign-5 TOOL-dIndexedDesign-4 TOOL-dIndexedDesign-14 TOOL-dIndexedDesign-10 TOOL-dIndexedDesign-11 TOOL-dIndexedDesign-15 TOOL-dIndexedDesign-3 |
| [2026-12-27-review-TOOL-dIndexedDesign-1-diff-review-round1.md](../reviews/2026-12-27-review-TOOL-dIndexedDesign-1-diff-review-round1.md) | diff-review | TOOL-dIndexedDesign-2 TOOL-dIndexedDesign-3 TOOL-dIndexedDesign-4 TOOL-dIndexedDesign-5 TOOL-dIndexedDesign-6 TOOL-dIndexedDesign-7 TOOL-dIndexedDesign-8 TOOL-dIndexedDesign-9 TOOL-dIndexedDesign-10 TOOL-dIndexedDesign-11 TOOL-dIndexedDesign-12 TOOL-dIndexedDesign-13 TOOL-dIndexedDesign-14 TOOL-dIndexedDesign-15 TOOL-dIndexedDesign-16 TOOL-dIndexedDesign-20 TOOL-dIndexedDesign-31 TOOL-dIndexedDesign-32 TOOL-dIndexedDesign-33 TOOL-dIndexedDesign-34 TOOL-dIndexedDesign-35 TOOL-dIndexedDesign-36 TOOL-dIndexedDesign-37 TOOL-dIndexedDesign-38 TOOL-dIndexedDesign-39 TOOL-dIndexedDesign-40 TOOL-dIndexedDesign-41 TOOL-dIndexedDesign-42 TOOL-dIndexedDesign-43 TOOL-dIndexedDesign-44 TOOL-dIndexedDesign-45 TOOL-dIndexedDesign-46 TOOL-dIndexedDesign-47 TOOL-dIndexedDesign-48 TOOL-dIndexedDesign-49 TOOL-dIndexedDesign-50 TOOL-dIndexedDesign-51 TOOL-dIndexedDesign-52 TOOL-dIndexedDesign-53 |
| [2026-12-27-review-TOOL-dIndexedDesign-1-diff-review-round2.md](../reviews/2026-12-27-review-TOOL-dIndexedDesign-1-diff-review-round2.md) | diff-review | TOOL-dIndexedDesign-2 TOOL-dIndexedDesign-3 TOOL-dIndexedDesign-4 TOOL-dIndexedDesign-5 TOOL-dIndexedDesign-6 TOOL-dIndexedDesign-7 TOOL-dIndexedDesign-8 TOOL-dIndexedDesign-9 TOOL-dIndexedDesign-10 TOOL-dIndexedDesign-11 TOOL-dIndexedDesign-12 TOOL-dIndexedDesign-13 TOOL-dIndexedDesign-14 TOOL-dIndexedDesign-15 TOOL-dIndexedDesign-16 TOOL-dIndexedDesign-20 TOOL-dIndexedDesign-31 TOOL-dIndexedDesign-32 TOOL-dIndexedDesign-33 TOOL-dIndexedDesign-34 TOOL-dIndexedDesign-35 TOOL-dIndexedDesign-36 TOOL-dIndexedDesign-37 TOOL-dIndexedDesign-38 TOOL-dIndexedDesign-39 TOOL-dIndexedDesign-40 TOOL-dIndexedDesign-41 TOOL-dIndexedDesign-42 TOOL-dIndexedDesign-43 TOOL-dIndexedDesign-44 TOOL-dIndexedDesign-45 TOOL-dIndexedDesign-46 TOOL-dIndexedDesign-47 TOOL-dIndexedDesign-48 TOOL-dIndexedDesign-49 TOOL-dIndexedDesign-50 TOOL-dIndexedDesign-51 TOOL-dIndexedDesign-52 TOOL-dIndexedDesign-53 |

<!-- /gen:spec-records -->

## 1. Goal

The hand-off from Design to Build reads the unit's design state as the policy key `design.handoff`
says: `derived-ready` admits a unit only when its derived state is READY, `ready-plus-audit` also
wants a spec-audit record pinning a Tier-2 unit's current revision, and `status-and-tier` keeps
today's floor. When the gap was found `--dispatch` refused only MISSING and THIN (gap-design-04).
TOOL-dBoundRoles-11 has since landed a hold there on a FORKED unit, under `run.on-owner-question`; the move
into `BUILDING` still checks no design state, and no dispatch reads a unit's coverage or its audit. This
unit closes those at the Design exit and at every dispatch.

## 2. Scope (IN)

- **S1** — `check_handoff_unit <value> <unit> <spec> <state> <audit>` in `tools/unattended/unattended.sh`,
  a pure function beside `plan_state`, sliceable as that function is (its own awk, no global read):
  it prints nothing and returns 0 to admit, or prints one reason line and returns 1 to refuse, by
  the table in §4 "The hand-off table". Observed by AC1, AC2, AC3, AC4.
- **S2** — The arms in `check_design_exit` (TOOL-dIndexedDesign-16's I5): they grade the units of every
  build, a build with no coverage included. At the move into `BUILDING` they grade each roster unit that
  has a spec, except one whose spec reads `CLOSED` or `WONTDO`, which is handed to no build; at
  `--dispatch` they grade the one unit it names, whatever its status reads. The arms read
  `design.handoff` once per call through I3's shell form, spelled
  `"$_hopy" "$_hopol/policy.py" get design.handoff`, take each unit's state from `derive_ready_state`
  (I4), read the audit verdict only under `ready-plus-audit`, and call S1; a refusal is fail 49 at
  `--dispatch`, where the FORKED hold above the exit has already refused a FORKED unit (§8 F6), and the
  refusal I5 gives the `BUILDING` move, each naming the unit, its state,
  the value and the remedy. Observed by AC6, AC7, AC8, AC9.
- **S3** — The audit-pin reader: a read-only mode `gen_build_index.py --audit-pins <slug>` printing
  one line per unit of that build, `<unit id>\t<header rev>\t<verdict>`, the verdict `current` when a
  spec-audit record pins the unit at its header revision or above, `past <N>` when the highest pin is
  below it and the revisions past it are not the audit's own fold, and `none` when no record pins it. It calls `derive_past_pin_ids` for `past` and reads the
  pins `read_bindings` gives, never a second `@rev-N` grammar (I6). Only a record bound `spec-audit`
  counts: a `coverage-lens` record (TOOL-dIndexedDesign-16 S9) pinning the unit is no audit for
  `ready-plus-audit`. Exit 0, or 2 naming a refused read.
  The driver reaches it through `tools/unattended/lib-unattended.sh#resolve_index_generator`.
  Observed by AC5.
- **S4** — The row of `design.handoff` in `tools/policy/catalogue.toml` gains its
  `summary` and `usage`, and `python tools/policy/policy.py lists --write` drains the name from
  `tools/policy/unsummarised-keys.txt`; the row's values and default stay as written. The literal
  call of S2 is the reader the policy kit's reader-coverage arm counts (`tools/policy/check_policy.py#scan_reader_keys`).
  Observed by AC10.
- **S5** — The stranded list: the build pass runs `plan_state` over every non-terminal spec at its
  base and writes the FORKED ones, each with its build and status, into the record
  `memory/builds/dIndexedDesign/build/<date>-build-TOOL-dIndexedDesign-1-forked-units.md`, the list the
  walkthrough's risk line asks for (walkthrough:432-433). Observed by AC11.
- **S6** — The docs: the `--dispatch` and `--phase` entries of `tools/unattended/VERBS.template.md`
  name the three values and what each refuses, copied to `memory/guides/UNATTENDED-VERBS.md`;
  `help/policy.md` names the driver as `design.handoff`'s consumer; `tools/memory-tree/README.md` states
  the audit-pin mode beside the generator's other modes that write nothing. This unit moves no kit
  version line: the lander mints them. Observed by AC12.
- **S7** — The witness-reader contract, in its own module `tools/loop/witness_readers.py`: the table
  `WITNESS_READERS`, one entry per armed item tag, each a reader `reader(repo, slug) -> (held, inputs)`
  answering as the inner `read_witness` of `tools/loop/position.py#derive_position_into` answers, `held`
  a bool and `inputs` the witnessing commits; `read_item_witness(repo, slug, tag, readers)` answering
  `(None, [])` for a tag no entry names; and `check_witness_readers(readers, stand_ins, items)`, which
  refuses an entry whose tag still holds a `[[stand-in]]` row or names no declared item, the
  `[[stand-in]]` rows read through `tools/loop/loop_table.py#read_stand_ins`. `derive_position_into`
  gains `readers`, defaulting to `WITNESS_READERS`, grades it once per call through
  `check_witness_readers` (a refusal is `invalid-input`), and its `read_witness` calls
  `read_item_witness` where it returns `(None, [])` today. An owning build arms its item by landing its
  entry and deleting its stand-in row in one landing; this unit arms none (§8 F5). The new module's
  own docstring and the loop README's "The position engine" state the table and the reader's shape;
  position's module docstring is unchanged, since its `WHAT THIS DOES NOT CHECK` line still reads true
  of an item whose build has not landed. The build run closes ask TOOL-dIndexedDesign-23 in `memory/builds/dIndexedDesign/BACKLOG.md`
  when this unit lands. Observed by AC13.

## 3. Non-goals (OUT)

- `check_design_exit` itself, its call sites and its coverage reading, with the units that reading covers:
  TOOL-dIndexedDesign-16 §4 specs and builds them. This unit adds arms, whose own units S2 states, and
  never re-specs the function.
- `derive_ready_state` and the UNCARRIED token: TOOL-dIndexedDesign-16's I4. Whether UNCARRIED is
  printed under each `design.coverage` value is that unit's.
- The pin-aware `specs-audited` term at `--close`, ask PLAY-dClosedLoop-21. It shares S3's reader, and
  this unit does not take it into scope: it changes the Definition-of-Done grader, a second mechanism.
- The re-dispatch and already-CLOSED refusals of ask TOOL-aHoistedPass-19; this unit answers its
  FORKED clause only.
- The write gate `tools/hooks/scratch-guard.js#checkBuildable` and its `BUILDABLE_STATUS`: unchanged under every value (§8 F1).
- Design review by policy and the audit's opt-in: TOOL-dIndexedDesign-3. This unit reads an audit's
  pin; it never asks for one to run.
- Arming `item.design.ready` or `item.design.exit` by deleting its `[[stand-in]]` row (§8 F5).

### Edges

- **consumes-from** `TOOL-dIndexedDesign-16` — `check_design_exit`, the I5 driver function S2 adds its arms into, with `derive_ready_state`, the I4 state S1 grades, and the rule that a `coverage-lens` record is no audit, which S3 keeps; without them S2 has no call site
- **consumes-from** `TOOL-dIndexedDesign-16` — `read_design_policy`, I3, whose shell form S2 spells as `policy.py get design.handoff`
- **consumes-from** external — `tools/loop/loop.toml`'s `[[item]]` rows for `item.design.ready` and `item.design.exit`, the latter `step.design`'s exit, and the `[[stand-in]]` rows of both, owner dIndexedDesign, landed
- **hands-off** external — ask PLAY-dClosedLoop-21, which can read S3's mode
- **hands-off** external — dRankedPlan, a child since edge E6: TOOL-dRankedPlan-2 and TOOL-dRankedPlan-3, whose Plan items' witness readers land through S7's `WITNESS_READERS` contract
- **hands-off** `TOOL-dIndexedDesign-46` — S7's witness-reader contract, which that unit's S12 reads for the one `[[stand-in]]` row among unit 38 S4's items, `item.design.ready`'s
- **hands-off** `TOOL-dIndexedDesign-8` — S7's `WITNESS_READERS` table, to which that unit's S11 adds the entry of `item.design.decompose` in the landing that deletes its `[[stand-in]]` row
- **hands-off** `TOOL-dIndexedDesign-20` — S7's `WITNESS_READERS` table, to which that unit's S10 adds the entry of `item.design.reentry` in the landing that deletes its `[[stand-in]]` row
- **hands-off** `TOOL-dIndexedDesign-36` — the dispatch refusals this unit adds, which that unit names in BUILD-METHOD M6 (report id 33, HIGH)
- **hands-off** `TOOL-dIndexedDesign-38` — the round-1 spec audit's minors that land on this spec, report ids 4, 9, 14, 24 and 44, each a scope item of that batch unit
- **hands-off** `TOOL-dIndexedDesign-41` — its `_hov` read and per-unit hand-off refusals, which that unit's S2 composes into `_dx_msg` in this unit's pass commit, adding no `fail` site (id 3)
- **hands-off** `TOOL-dIndexedDesign-49` — its `_hov` policy-read and per-unit hand-off refusals, composed into `_dx_msg`, which that unit's S2 counts as causes, each needing a test line that carries its own clause text at this unit's pass commit (id 19)

## 4. Design

### Evidence

Read at `04fefcde5c`.

- `tools/unattended/unattended.sh#verb_dispatch` loads the spec facts and calls
  `tools/unattended/unattended.sh#check_unit_spec`, which refuses MISSING and THIN and which
  `--check-specs` shares; it then refuses a DEFERRED spec, then holds a FORKED one as
  `run.on-owner-question` answers, every answer a fail 49 and some a parked row. A READY unit is admitted
  whatever its coverage or its audit.
- `plan_state` prints one of `THIN FORKED READY` for a spec, and takes the fork cutoff second and the
  fork-record cutoff fourth. Its body is sliced by the marker-contract harness and by
  `check-pass-order.sh`, which is why S1 is a sibling function and never an edit to it.
- `verb_phase` checks no design state before it writes `phase` and `witness`; its last check above the
  first write is `check_phase_gates`, the owner gates'.
- `tools/memory-tree/gen_build_index.py#derive_past_pin_ids`, `(units, records, root)`, returns
  `<id>@rev-<N>` for a unit whose header revision exceeds its highest pin, skips an unpinned unit, and
  leaves out a unit whose every later revision is the audit's own fold by
  `tools/memory-tree/design_lib.py#check_audit_fold`; `render_region` reads the pinned set beside it. The
  pins come from `tools/memory-tree/tree_lib.py#read_bindings`, through `read_id_pins`.
- `policy.py get <key>` reads the landed revision and never the working tree, and refuses with exit 2
  (`tools/policy/policy.py#cmd_get`); it prints `derived-ready` for `design.handoff` today, whose name is
  on `tools/policy/unsummarised-keys.txt`.
- Measured with `plan_state` over every non-terminal spec at `4bf0f400d`, the cutoff `2026-09-30`:
  49 read FORKED (38 DEFERRED, 6 SPECCED, 5 INPROGRESS) across 16 builds. PINNED at that sha; S5
  re-derives it at the pass's base.
- For S7: the inner `read_witness` of `tools/loop/position.py#derive_position_into`
  reads three kinds of item, a unit-table forward item, a step's exit and an item a recorded move
  names, and answers `(None, [])` for every other; the module docstring's `WHAT THIS DOES NOT CHECK`
  leaves "a witness reader for any item outside the three kinds above" to "the build that arms the
  item". `tools/loop/loop.toml` says a `[[stand-in]]` row's owner "deletes the row in the landing that
  arms the item's witness", and `tools/loop/loop_table.py#read_stand_ins` reads those rows ungraded.
  No module states the reader that landing adds.

### The hand-off table

`check_handoff_unit` reads the tier from the spec's status header (`Tier-1` or `Tier-2`) and grades:

| Value | State | Audit verdict | Verdict |
|---|---|---|---|
| any | `MISSING` or `THIN` | not read | refuse: M2's hard floor holds under every value |
| `derived-ready` | `READY` | not read | admit |
| `derived-ready` | `FORKED` or `UNCARRIED` | not read | refuse |
| `ready-plus-audit` | not `READY` | not read | refuse, as under `derived-ready` |
| `ready-plus-audit` | `READY`, Tier-1 | not read | admit |
| `ready-plus-audit` | `READY`, Tier-2 | `current` | admit |
| `ready-plus-audit` | `READY`, Tier-2 | `past <N>`, `none` or unread | refuse |
| `status-and-tier` | `FORKED`, `UNCARRIED` or `READY` | not read | admit |
| a value outside the three | any | not read | refuse, naming the value |

A refusal line reads `hand-off refused — <unit> · <state> · design.handoff <value>[ · audit <verdict>]:
<remedy>`. The remedies: resolve the §8 forks (FORKED), carry the clause (UNCARRIED), run a spec audit
pinning `<unit>@rev-<N>` (an audit verdict), or set `design.handoff` in `.governance/policy.toml`.
Under `ready-plus-audit` a generator that does not resolve, or a mode that exits 2, is the verdict
`unread` and refuses: the gate denies by default rather than reading an unknown as an audit.

### The audit-pin mode

`--audit-pins <slug>` makes the two reads the render's plan makes and renders no artifact: it takes that
slug's build from `collect`, the read the plan starts with, its units with their header `rev`, and the
records of that build's folder from `read_bindings`, each with its `pins`. For each unit, in
unit order, the highest pin any `spec-audit` record gives it decides the verdict; `past` is exactly
the set `derive_past_pin_ids` returns, so a unit its audit's own fold carried past the pin reads
`current`, and a unit with no pin is `none`. A slug `collect` returns no build for
is exit 2 naming it. The mode writes nothing.

### The calls

S2's arms sit inside `check_design_exit` after its own coverage reading:

```bash
_hov=$("$_hopy" "$_hopol/policy.py" get design.handoff) || { fail 49 "...the policy read refused..."; return 1; }
# per unit graded, in every build: each roster unit not CLOSED or WONTDO, or the one a dispatch names:
_hoa=-; [ "$_hov" = ready-plus-audit ] && _hoa=$(audit verdict of $u from --audit-pins, or unread)
check_handoff_unit "$_hov" "$u" "$spec" "$(derive_ready_state "$spec")" "$_hoa" || refuse
```

`_hopy` and `_hopol` are the python and the policy kit directory I3's shell form resolves, by
`resolve_python` and `resolve_kit_dir` as `read_lease_policy` resolves them; `derive_ready_state` reads the
two cutoffs `load_fork_cutoff` set; the call
keeps `policy.py get design.handoff` literal so the reader-coverage arm sees it. The pin mode runs once
per call, never per unit.

### Inventory

| Minted | Kind | Lexicon cell |
|---|---|---|
| `check_handoff_unit` | shell function, `unattended.sh` | `sh.function`, asked at the pass |
| `--audit-pins` | mode of `gen_build_index.py` | none |
| `current`, `past <N>`, `none`, `unread` | audit verdicts, S3 and S1 | none |
| `…-TOOL-dIndexedDesign-1-forked-units.md` | research record | none |
| `witness_readers.py` | module, `tools/loop/`, S7 | none, no `py.file` cell is declared |
| `WITNESS_READERS` | module constant, S7's reader table | none, no `py.constant` cell is declared |
| `read_item_witness` | function, S7 | `py.function`, asked at the pass |
| `check_witness_readers` | function, S7 | `py.function`, asked at the pass |
| `witness-armed`, `witness-armed-stand-in` | `position.py --fixture --plant` cases, S7 | none |

### Migration

S5's record is the migration's evidence: every FORKED non-terminal spec it lists is refused at its
build's move into `BUILDING` under the default, and is already held at its next dispatch. Resolving its §8
clears both; `status-and-tier` in the policy file clears the first alone (§8 F6). No spec is edited by this unit.

### Rollout

Live at landing under the catalogue default `derived-ready`, the owner's D1 answer
(walkthrough:437-439). `status-and-tier` in a committed `.governance/policy.toml` is the switch back to
today's floor; a parent build runs before this build's run, so no ancestor is stranded by it.

### Files touched (estimate)

- `tools/unattended/unattended.sh`: S1, S2
- `tools/unattended/unattended.test.sh`: the arms of §7
- `tools/memory-tree/gen_build_index.py`: S3 and its selftest arm
- `tools/memory-tree/README.md`: S6, the audit-pin mode
- `tools/policy/catalogue.toml`: S4's two fields
- `tools/policy/unsummarised-keys.txt`: drained by `lists --write`
- `tools/unattended/VERBS.template.md` and its copy `memory/guides/UNATTENDED-VERBS.md`: S6
- `help/policy.md`: S6
- `tools/loop/witness_readers.py`: S7, new
- `tools/loop/position.py`: S7's `readers` argument, its call in `read_witness` and the two plant cases;
  its module docstring unchanged
- `tools/loop/README.md`: S7's shape under "The position engine"
- `memory/project/shell-role.txt`: the rows of the grown driver and its suite, moved through the widen
  record `2026-12-26-build-TOOL-dIndexedDesign-1-widen-8`
- `memory/map/generated/symbols.json`, `memory/LIVE.md` and the build's `README.md`: rendered, never edited
- S5's record, under the build's `build/` folder

No kit version line is among them: the version lines are left to the lander.

### Alternatives rejected

- **A FORKED arm in the `--dispatch` case beside THIN.** The hold TOOL-dBoundRoles-11 landed is that arm:
  it refuses FORKED at dispatch alone and leaves the `BUILDING` move and the three values unread; the Design exit is where the clause reads it.
- **A shell awk over spec-audit Serves lines for the pin.** Lost to I6: a second `@rev-N` grammar
  beside `tools/memory-tree/tree_lib.py#build_id_token_re` is the copy the shared interface forbids.
- **The README's rendered `Ids whose spec moved past its audited revision` line.** Lost to the
  driver's own rule that a rendered line is never evidence (the comment above its `specs-audited` item),
  and it is stale between renders.

## 5. Production-readiness checklist

- security — the gate denies by default: an unknown value, a refused policy read or an unread audit
  refuses; the policy file is read at the landed revision, so an uncommitted edit cannot open it.
- perf / scale — one policy read and at most one generator run per `check_design_exit` call; S1 is one
  awk per unit.
- error / empty / loading states — a build with no unit graded passes S2 vacuously and
  `check_design_exit` announces its population (I5); `--audit-pins` exits 2 on an unknown slug.
- observability — every refusal names the unit, the state, the value and the remedy.
- risks — the FORKED non-terminal specs, 49 of them (PINNED, `4bf0f400d`), refuse their builds' move into
  `BUILDING`; S5 lists them with their builds.
- testing — the arms of §7, each on a planted spec, a planted pin and a committed policy file.
- migration — S5's record; no data moves.
- user docs — `memory/guides/UNATTENDED-VERBS.md` through its template, and `help/policy.md`.

## 6. Acceptance criteria

- **AC1** — When `check_handoff_unit` is sliced from `unattended.sh` and run with value
  `derived-ready` over a Tier-2 spec with state `FORKED`, it prints one `hand-off refused` line naming
  `FORKED` and returns 1; with state `READY` it prints nothing and returns 0.
  Red when: a FORKED unit is admitted under `derived-ready`.
- **AC2** — When the same slice runs value `derived-ready` with state `UNCARRIED`, it refuses naming
  `UNCARRIED`; with value `status-and-tier` and either `FORKED` or `UNCARRIED` it admits; with any
  value and state `THIN` it refuses.
  Red when: `status-and-tier` refuses a FORKED unit, or any value admits THIN.
- **AC3** — When the slice runs value `ready-plus-audit` over a Tier-2 spec at state `READY` with audit
  verdict `none`, it refuses naming `ready-plus-audit` and `none`; with `past 1` it refuses; with
  `current` it admits; over a Tier-1 spec at `READY` with `none` it admits.
  Red when: a Tier-2 READY unit with no pinned audit is admitted, which is the clause's planted case.
- **AC4** — When the slice runs a value outside the three, such as `ready`, it refuses naming the value.
  Red when: an unknown value admits.
- **AC5** — When `python gen_build_index.py --audit-pins tHand` runs in a fixture repository whose build
  holds three Tier-2 units at rev-2, one pinned `@rev-2`, one pinned `@rev-1` and one named by a
  spec-audit record with no pin, it prints `current`, `past 1` and `none` in unit order and exits 0; an
  unknown slug exits 2.
  Red when: an unpinned unit reads `current`, or a pin below the header reads anything but `past`.
  fixture: the selftest builds the repository; none exists in the tree.
- **AC6** — When `bash unattended.sh --dispatch tHand --pass TOOL-tHand-1 --writes a.txt` runs in a
  preflighted fixture run whose unit 1 reads FORKED and whose repository holds no policy file, it exits
  1 printing one fail-49 line naming `TOOL-tHand-1` and `FORKED`, the hold's, and no `hand-off refused`
  line, since the hold sits above the exit (§8 F6); with that unit's fork resolved, the dispatch passes the
  hold and, under the default `derived-ready`, the hand-off.
  Red when: the default admits the FORKED unit, or the exit refuses it before the hold can park it.
  fixture: the driver suite's preflighted slug fixture, the policy kit installed beside it.
- **AC7** — When the fixture repository commits `.governance/policy.toml` setting `design.handoff` to
  `ready-plus-audit` and the same `--dispatch` runs for a READY Tier-2 unit with no spec-audit
  record, it refuses naming `ready-plus-audit` and `none`; after a committed spec-audit record whose
  Serves line pins `TOOL-tHand-1@rev-1`, it passes the hand-off.
  Red when: the planted `ready-plus-audit` hand-off with no audit is admitted.
  fixture: as AC6; the file is committed because `get` reads the landed revision.
- **AC8** — When the committed policy file sets `status-and-tier`, `--phase tHand BUILDING <sha>` moves with
  the FORKED unit of AC6 in the roster, and `--dispatch` of that unit prints no `hand-off refused` line, its
  one refusal being the FORKED hold's; for a THIN unit it still refuses with today's THIN line.
  Red when: the hand-off refuses a FORKED unit under `status-and-tier`, or admits THIN.
  fixture: as AC6.
- **AC9** — When `bash unattended.sh --phase tHand BUILDING <sha>` runs over the same fixture with one
  roster unit FORKED and no policy file, it refuses naming that unit and writes no `phase` fact; with
  every unit READY it moves.
  Red when: the run reaches BUILDING with a FORKED unit under `derived-ready`.
  fixture: as AC6; the call site is TOOL-dIndexedDesign-16's.
- **AC10** — When `python tools/policy/policy.py get design.handoff` runs with no policy file, it prints
  `derived-ready`; after `policy.py lists --write`, `grep -c design.handoff
  tools/policy/unsummarised-keys.txt` prints 0; `git grep -c 'policy.py" get design.handoff' --
  tools/unattended/unattended.sh` prints at least 1.
  Red when: the row lacks `summary` or `usage`, or no literal reader exists.
- **AC11** — When the pass's base is read, the record `…-forked-units.md` lists exactly the specs that
  `plan_state` reads FORKED among the non-terminal specs at that base, each with its build and status.
  Red when: a FORKED non-terminal spec is missing from the record, or a READY one is listed.
  figure: DERIVED at the pass's base; 49 at `4bf0f400d` is the PINNED reading of §4.
- **AC12** — When `grep -n design.handoff memory/guides/UNATTENDED-VERBS.md` runs, it prints the
  `--dispatch` entry's sentence naming `derived-ready`, `ready-plus-audit` and `status-and-tier`, and
  the template `tools/unattended/VERBS.template.md` carries the same bytes.
  Red when: the guide and its template differ, or a value is unnamed.
- **AC13** — When `python tools/loop/position.py --fixture --plant witness-armed` runs, over a fixture
  definition whose item outside the three read kinds has its `[[stand-in]]` row deleted and a planted
  reader entry in the `readers` it passes, the `witnesses` field maps that item `held` where it read
  `unread` with no entry, and the run prints `position: fixture · witness-armed · held`; the plant
  `witness-armed-stand-in`, the same entry with the stand-in row kept, answers `invalid-input` naming
  the item and its stand-in row. `grep -n WITNESS_READERS tools/loop/README.md` prints the sentence
  stating the reader's shape.
  Red when: a planted reader's item still reads `unread`, or an entry beside a kept stand-in row is
  admitted.
  fixture: the plant builds its scratch repository; none exists in the tree.

## 7. Gates

`unattended kit gate` · `build-index selftest` · `memory hygiene` · `policy check` · `policy fixtures` · `recall floor` · `recall floor arms` · `tier2-review self-test` · `harness arms (fail branches armed or pinned)` · `kit version markers` · `spec tokens (a spec's own names resolve)` · `driver populations (verbs rowed, free-text verbs driven, conf keys defaulted)` · `branch-guard self-test` · `scratch-guard self-test` · `loop position fixtures` · `loop definition` · `govkit selftest`

New arm: tools/unattended/unattended.test.sh · covers AC1 AC2 AC3 AC4 AC6 AC7 AC8 AC9 · the slice cases and the fixture run's three committed policy values, its failing case a Tier-2 READY unit with no pinned audit dispatched under `ready-plus-audit` · none

New arm: tools/memory-tree/gen_build_index.py · covers AC5 · the `--selftest` arm building three units pinned current, past and not at all, its failing case an unpinned unit read `current` · none

New arm: tools/loop/position.py · covers AC13 · the `witness-armed` and `witness-armed-stand-in` plant cases that `--selftest` runs, its failing case a reader entry admitted beside its kept `[[stand-in]]` row · none

## 8. Open questions

- **F1 — What does `status-and-tier` grade at the hand-off?** Options: (a) today's floor at the
  dispatch, MISSING and THIN refused and every other state admitted, the status and tier admission
  left to the write gate's `checkBuildable` and its `BUILDABLE_STATUS`;
  (b) `check_design_exit` grading status and tier itself, a shell copy of `BUILDABLE_STATUS`. (b)
  copies a table the hook owns, and under the harness a unit goes from OPEN or DEFERRED straight to
  CLOSED in its build commit, so a Tier-2 INPROGRESS rule would refuse every harness dispatch.
  RESOLVED (agent, 2026-10-28, delegated): (a), rung 1: flow-steps:246 reads "under `status-and-tier`,
  each spec's status and tier, as today", and the recut record names today's tool as that arm
  (recut:225). widens: none · relaxes: none
- **F2 — Does `ready-plus-audit` owe the audit of a Tier-1 unit?** Options: (a) Tier-2 units only;
  (b) every unit. (b) asks a multi-agent review of a change that owes none (`memory/TEMPLATE-SPEC.md`,
  "Tiers"). RESOLVED (agent, 2026-10-28, delegated): (a), rung 1: the clause says "READY plus a Tier-2
  audit", and the design record's candidate reads "For Tier-2, also require a spec-audit record naming
  the spec at its current rev" (research-design:105). widens: none · relaxes: none
- **F3 — Which record is "an audit"?** Options: (a) a spec-audit record pinning the unit at its header
  revision or above (I6); (b) any spec-audit record naming the unit, as `--close`'s term reads today.
  (b) admits a unit revised past its audit, the defect ask PLAY-dClosedLoop-21 names. RESOLVED (agent,
  2026-10-28, delegated): (a), rung 3, the most feature-rich survivor, through the pins TOOL-dTrueNorth-5
  landed. widens: none · relaxes: none
- **F4 — How does the driver read the pin?** Options: (a) a read-only generator mode over
  `derive_past_pin_ids`, reached through `resolve_index_generator`; (b) an awk over Serves lines in the
  driver; (c) the README's rendered line. (b) is a second grammar I6 forbids and (c) a rendered line
  the driver refuses as evidence. RESOLVED (agent, 2026-10-28,
  delegated): (a), rung 3. widens: none · relaxes: none
- **F5 — Does this unit arm `item.design.exit` by deleting its `[[stand-in]]` row?** Options: (a) keep
  the row TOOL-dDeclaredLoop-13 S8 lists, whose stand-in, the mover naming its witnessing commit, now
  carries this unit's refusal at the `BUILDING` move; (b) arm it now. (b) needs the witness reader an
  owning build lands, and at HEAD `418a4dfed` no module states that contract: `tools/loop/loop.toml`
  names it in one comment and `tools/loop/position.py#derive_position_into` reads no item outside its
  three kinds. The same table gives `item.design.ready` a stand-in row too, and this unit keeps that
  row on the same ground it keeps exit's: S2's arms grade readiness at `--dispatch` and the `BUILDING`
  move. RESOLVED (agent, 2026-10-28, delegated): (a), rung 3. The ask this fork once filed,
  TOOL-dIndexedDesign-23, is withdrawn: this unit builds the witness-reader contract itself as S7,
  and arms neither item with it. The build run closes that row when this unit lands.
  widens: none · relaxes: none
- **F6 — What does `status-and-tier` leave of the FORKED hold `--dispatch` now carries?** F1's floor was
  MISSING and THIN; TOOL-dBoundRoles-11 S6 has since landed a hold refusing a FORKED unit there as
  `run.on-owner-question` answers. Options: (a) `design.handoff` grades this unit's own arms alone and the
  hold stands under every value, so `status-and-tier` admits FORKED at the hand-off and at the move into
  `BUILDING`, and the hold still refuses its dispatch; (b) `status-and-tier` switches the hold off. (b) makes
  one key relax another key's refusal and undoes a landed unit of another build. Under (a) the clause holds,
  since the hold is part of what the driver grades "as today". options: a > b · pick: a · admitted-by:
  principle.p18 · RESOLVED (agent, 2026-12-26, delegated): (a). widens: none · relaxes: none

## 9. Revision log

- rev-1 · 2026-10-28 · initial draft, from the packet's Items 1, v2:1287 and :1604, flow-steps:246-247,
  walkthrough D1 and its risk line, research-design:105, scout A's row 1 and interfaces 1, 3, 4 and 5,
  and the spec brief's I3 to I6.
- rev-2 · 2026-10-28 · §3 · the Edges block gains the hands-off bullets mirroring the consumes-from edges of TOOL-dIndexedDesign-36, TOOL-dIndexedDesign-38,
  promoted by the round-1 spec audit of this build; nothing else moved.
- rev-3 · 2026-10-28 · §3 · the Edges block gains the hands-off bullet mirroring the consumes-from
  edge of TOOL-dIndexedDesign-41, promoted by the round-1 spec audit of units 31 to 38; nothing else
  moved.
- rev-4 · 2026-10-28 · §3 · the Edges block gains the hands-off bullet mirroring the consumes-from
  edge of TOOL-dIndexedDesign-49, promoted by the round-1 spec audit of units 39 to 46; nothing else
  moved.
- rev-5 · 2026-11-05 · §3, its Edges · §8 F5 · the external edge and the non-goal name
  TOOL-dDeclaredLoop-13 S8's stand-in row for `item.design.ready` beside exit's, and F5, its pick
  untouched, keeps that row on exit's ground and cites the parent by section, row 3 of
  `2026-11-05-build-TOOL-dIndexedDesign-1-parents-crosscheck`, by the brief prompts/2026-11-05-prompt-TOOL-dIndexedDesign-1-parents-reground.md
- rev-6 · 2026-12-03 · §7 · the leg line gains `driver populations (verbs rowed, free-text verbs driven, conf keys defaulted)`, `branch-guard self-test`, `scratch-guard self-test`, each tripped by a path Files touched already names, as the spec-token checker named it at 7c685cecc, by the brief 2026-12-03-prompt-TOOL-dIndexedDesign-1-spec-tokens-brief; nothing else moved.
- rev-7 · 2026-12-04 · §2 S7 · §3 Edges · §4 Evidence, Inventory, Files touched · §6 AC13 · §7 · §8 F5 · the external edge re-cites `tools/loop/loop.toml`'s rows and drops the wait, F5's ask is withdrawn and S7 builds the witness-reader contract in `tools/loop/witness_readers.py`, consumed by TOOL-dIndexedDesign-46, by the brief 2026-12-04-prompt-TOOL-dIndexedDesign-1-askfold-brief and the record 2026-12-04-build-TOOL-dIndexedDesign-1-askfold, rows 1, 2, 37.
- rev-8 · 2026-12-04 · §3 Edges · the Edges block gains the hands-off external line naming TOOL-dRankedPlan-2 and TOOL-dRankedPlan-3 as readers of S7's witness-reader contract under edge E6, by the record 2026-12-04-prompt-PLAY-dClosedLoop-1-owner-edges and deviation 532, row 2.
- rev-9 · 2026-12-26 · §1 · §2 S2 to S4 · §3, its Edges · §4 Evidence, The audit-pin mode, The calls, Migration, Alternatives rejected · §5 · §6 AC6, AC8 · §7 · §8 F1, F4, F6 · §10 · code re-cited by symbol; `--dispatch` now holds a FORKED unit itself, so the hand-off's FORKED refusal binds at the move into `BUILDING` and F6 keeps the hold under every value; `derive_past_pin_ids` leaves out an audit's own fold; `derive_ready_state` takes no cutoff; the leg line gains `govkit selftest`; the Edges name the one stand-in row unit 46 reads and gain the hands-off to TOOL-dIndexedDesign-8 and TOOL-dIndexedDesign-20 for `WITNESS_READERS`, by `2026-12-26-prompt-TOOL-dIndexedDesign-1-reground-brief`.
- rev-10 · 2026-12-26 · §2 S2, S6, S7 · §3 · §4 The audit-pin mode, The calls, Files touched · folds
  `2026-12-26-build-TOOL-dIndexedDesign-1-deviation-541`, `2026-12-26-build-TOOL-dIndexedDesign-1-deviation-542`,
  `2026-12-26-build-TOOL-dIndexedDesign-1-deviation-543` and `2026-12-26-build-TOOL-dIndexedDesign-1-deviation-544`:
  the hand-off grades every build and leaves a terminal roster unit out; position's module docstring is
  unchanged; the audit-pin mode renders nothing; the files the pass wrote, with no version line.

## 10. Reuse audit

The seams extended are `check_design_exit` and `derive_ready_state` (TOOL-dIndexedDesign-16, I4 and
I5), `tools/unattended/unattended.sh#plan_state` (called, never edited),
`tools/memory-tree/gen_build_index.py#derive_past_pin_ids` with `tools/memory-tree/tree_lib.py#read_bindings`
for the pin, `tools/unattended/lib-unattended.sh#resolve_index_generator` to reach it, and I3's
literal `policy.py get` read. `python tools/codebase-map/reuse_lookup.py "refuse a build dispatch when
the unit spec has an unresolved fork or lacks an audit at its current revision"` ranked name-token
helpers first (`build`, `has`, `units`, `audit`) and then `read_spec_revisions` and `parse_spec_h1`;
none grades a hand-off, so the hand-off table is new and every reader it calls exists. Scout A's row 1
held against source at `4bf0f400d`, where the THIN case stood alone; at `04fefcde5c` the FORKED hold
stands beside it (§4 Evidence). The recall probe surfaced ask TOOL-aHoistedPass-19 (`--dispatch` refuses no
FORKED unit), which §3 scopes.
S7 extends the inner `read_witness` of `tools/loop/position.py#derive_position_into` at its
`(None, [])` return, and reads the stand-in rows through `tools/loop/loop_table.py#read_stand_ins`;
`grep -rn 'witness reader' tools/loop/` finds only the docstring line that defers it.

Recall terms used: `python tools/memory-recall/query.py "how does the dispatch hand-off refuse a forked or unaudited unit spec" --terms "dispatch hard floor plan_state FORKED THIN READY spec-audit pin rev derive_past_pin_ids handoff"`
