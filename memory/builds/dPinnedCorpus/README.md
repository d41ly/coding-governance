---
slug: dPinnedCorpus
slug-grammar: words=1-3 style=humorous date=none
opened: 2026-12-23
ids: TOOL-dPinnedCorpus-1 TOOL-dPinnedCorpus-2 TOOL-dPinnedCorpus-3 TOOL-dPinnedCorpus-4
authorized-by: slug
asks: TOOL-dCalibratedLens-50 TOOL-dEasedEffort-3 TOOL-dGroundRules-100
caused-by: d5b2070e-2545-46b6-b812-bb982e695a94
---

# dPinnedCorpus — the 3 filed ask(s) this build carries

## The problem this build exists to solve
`test_recall_floor.py` exits 1 at e0f261ed, 22/26 arms. Its single-pair arms grade the bare question over the LIVE records set, and as the corpus grew question 8 (TOOL-aWrittenMethod-6) fell from rank 5 to rank 6, so h went 10 -> 9 and the baseline reads 0.7500 < 0.81. The arms' literals and their 0.81 pin are derived from h=10 R=12, so the corpus moving reds the arms with check-recall.py unchanged. Separately the held memory-recall selftest dies on `80 arms declared, 83 ran`: three arms of dTotalRecall never joined the order list. Asks: TOOL-dEasedEffort-3 TOOL-dGroundRules-100 TOOL-dCalibratedLens-50.

## Expected improvements
- The floor arms grade check-recall.py over a corpus pinned at one revision, so a new record can no longer red them.
- The 0.81 pin and every literal stay; no floor is lowered.
- The selftest declares every arm it runs, and its pin ends an unbroken chain.

## Detriments if this is not built
- Two held suites stay red on the daily job and a BLOCKER stays open.
- Every landing that runs the arms keeps reading an inherited red.

## Build-level rules
- Scaffolded from the `asks:` key above; the owner's commit of this folder IS the authorization a run asserts.
- This README carries no grant key, so it grants nothing that a spec does not.
- No floor, pin or literal moves; the fix is the arms' input, never their threshold.

## Parked decisions

<!-- roster:units -->
<!-- /roster:units -->

<!-- gen:build-index -->
**Build status:** INPROGRESS · 4 unit(s) · node d · opened 2026-12-23 · streams tooling
ids TOOL-dPinnedCorpus-1 TOOL-dPinnedCorpus-2 TOOL-dPinnedCorpus-3 TOOL-dPinnedCorpus-4

<!-- gen:build-units -->
| Unit | Order | Tier | Status | Rev | Last change |
|---|---|---|---|---|---|
| [TOOL-dPinnedCorpus-1 — extract.py reads every corpus blob of a revision through one held-open cat-file process](spec/2026-12-23-spec-TOOL-dPinnedCorpus-1.md) | — | 2 | INPROGRESS | rev-1 | 2026-12-23 |
| [TOOL-dPinnedCorpus-2 — the floor arms extract their base corpus at one pinned revision, not from the moving tree](spec/2026-12-23-spec-TOOL-dPinnedCorpus-2.md) | — | 1 | INPROGRESS | rev-2 | 2026-12-23 |
| [TOOL-dPinnedCorpus-3 — the memory-recall selftest declares the three arms it runs, and its pin moves 81 -> 83](spec/2026-12-23-spec-TOOL-dPinnedCorpus-3.md) | — | 1 | INPROGRESS | rev-1 | 2026-12-23 |
| [TOOL-dPinnedCorpus-4 — the round-1 diff review's two minors: the docstring's stale arm count, and the three asks' filed reds attributed](spec/2026-12-23-spec-TOOL-dPinnedCorpus-4.md) | — | 1 | SPECCED | rev-1 | 2026-12-23 |
<!-- /gen:build-units -->

Records: 25 bound to this build, across 4 record folder(s).

Ids no record names: none — every unit id is named by a record.

Ids no `spec-audit` record has ever named: TOOL-dPinnedCorpus-1 TOOL-dPinnedCorpus-2 TOOL-dPinnedCorpus-3 TOOL-dPinnedCorpus-4.

Ids whose spec moved past its audited revision: none — 0 of 4 unit id(s) carry a pin.
<!-- /gen:build-index -->

<!-- gen:build-order -->

*No spec under this build declares an `order` verb; the build order is whatever its authored plan states.*
<!-- /gen:build-order -->

<!-- gen:build-edges -->

*This build declares no parent and no build declares it as one.*
<!-- /gen:build-edges -->

<!-- gen:build-routes -->

| Purpose | Read |
|---|---|
| the units | the units table above |
| briefs | `2026-12-23-prompt-TOOL-dPinnedCorpus-4-2-spec-writer.md`, `2026-12-23-prompt-TOOL-dPinnedCorpus-4-1-prompt-writer.md` and 15 more under prompts/ |
| reviews | `2026-12-23-review-TOOL-dPinnedCorpus-1-diff-review-round1.md` (CLEAN WITH FIXES) |
| deviation | `2026-12-23-build-TOOL-dPinnedCorpus-2-deviation-2.md`, `2026-12-23-build-TOOL-dPinnedCorpus-2-deviation-1.md` |
| research | `2026-12-23-build-TOOL-dPinnedCorpus-2-baseline-probe.md` |
| logs | `2026-12-23-build-TOOL-dPinnedCorpus-3-1-acceptance-ledger.md`, `2026-12-23-build-TOOL-dPinnedCorpus-2-1-acceptance-ledger.md` and 2 more under build/ |
| card ref | `refs/gov/builds/dPinnedCorpus/card` |
<!-- /gen:build-routes -->
