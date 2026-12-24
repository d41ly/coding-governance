---
slug: aScopedCheck
opened: 2026-12-23
ids: TOOL-aScopedCheck-1 TOOL-aScopedCheck-2 TOOL-aScopedCheck-3 TOOL-aScopedCheck-4 TOOL-aScopedCheck-5
---

# aScopedCheck — the text checks read the files a pass wrote, and skip saved prompt logs

## The problem this build exists to solve

The text checks read the whole tree to grade one file, so a builder commits first and learns of a bad
citation or figure from the pass legs. They also grade saved prompt logs, whose text nobody may edit. And
a spec writer runs four checks by hand, one after another. This build answers three asks of the build
aCountedHours, as one attended build with three units. It authorizes no unattended run.

## Expected improvements

- A builder sees a citation or figure fault in its own files in seconds, before it commits.
- A rendered prompt never needs a list row or a widen record for a figure or a citation it quotes.
- A spec writer runs one command and waits for the slowest of its four checks, not for their sum.

## Detriments if this is not built

- Pass legs keep going red on the wording of records, and each red costs another run of them.

## Build-level rules

- The units share files, so they build one after another in the order 1, 2, 3.
- The owner declined a spec audit for this family of fixes on 2026-12-22. One closing diff review covers the three units.
- The review found nothing at blocker or high. Its items below that are one fix pass of unit 1, with a record and no spec, as
  the owner ruled on 2026-12-22 (TOOL-aCountedHours-17).
- The ask TOOL-aCountedHours-20 stays open. Unit 3 answers only its `--help` part, and two other sessions build the rest.
- The held self-test suites run only on the owner's typed opt-in. The close names the ones this build owes.
- Nobody merges or pushes this build without the owner's word. Its slug was not claimed on the remote, since that is a push.

## Parked decisions

none

<!-- roster:units -->
<!-- /roster:units -->

<!-- gen:build-index -->
**Build status:** CLOSED · 3 unit(s) · node a · opened 2026-12-23 · streams tooling
ids TOOL-aScopedCheck-1 TOOL-aScopedCheck-2 TOOL-aScopedCheck-3 TOOL-aScopedCheck-4 TOOL-aScopedCheck-5

<!-- gen:build-units -->
| Unit | Order | Tier | Status | Rev | Last change |
|---|---|---|---|---|---|
| [TOOL-aScopedCheck-1 — the citation check and the number arm read the files they are handed](spec/2026-12-23-spec-TOOL-aScopedCheck-1.md) | 1 | 2 | CLOSED | rev-2 | 2026-12-23 |
| [TOOL-aScopedCheck-2 — no pin check grades a saved prompt log](spec/2026-12-23-spec-TOOL-aScopedCheck-2.md) | 2 | 2 | CLOSED | rev-1 | 2026-12-23 |
| [TOOL-aScopedCheck-3 — one command runs a spec writer's four checks](spec/2026-12-23-spec-TOOL-aScopedCheck-3.md) | 3 | 2 | CLOSED | rev-1 | 2026-12-23 |
<!-- /gen:build-units -->

Records: 31 bound to this build, across 4 record folder(s).

Ids no record names: none — every unit id is named by a record.

Ids no `spec-audit` record has ever named: TOOL-aScopedCheck-1 TOOL-aScopedCheck-2 TOOL-aScopedCheck-3.

Ids whose spec moved past its audited revision: none — 0 of 3 unit id(s) carry a pin.
<!-- /gen:build-index -->

<!-- gen:build-order -->

| Step | Units | Parallel |
|---|---|---|
| 1 | `TOOL-aScopedCheck-1` | no |
| 2 | `TOOL-aScopedCheck-2` | no |
| 3 | `TOOL-aScopedCheck-3` | no |

A step's `Parallel` yes means its units share an order; `doc.build-method#m6-passes-commits-parallelism` still sequences two of them whose write sets intersect at dispatch.
<!-- /gen:build-order -->

<!-- gen:build-edges -->

*This build declares no parent and no build declares it as one.*
<!-- /gen:build-edges -->

<!-- gen:build-routes -->

| Purpose | Read |
|---|---|
| the units | the units table above |
| briefs | `2026-12-23-prompt-TOOL-aScopedCheck-3-2-builder.md`, `2026-12-23-prompt-TOOL-aScopedCheck-3-1-prompt-writer.md` and 12 more under prompts/ |
| reviews | `2026-12-24-review-TOOL-aScopedCheck-1-closing-diff-round2.md` (CLEAN WITH FIXES), `2026-12-23-review-TOOL-aScopedCheck-1-closing-diff-round1.md` (CLEAN WITH FIXES) |
| deviation | `2026-12-23-build-TOOL-aScopedCheck-1-deviation-3.md`, `2026-12-23-build-TOOL-aScopedCheck-1-deviation-2.md` and 1 more under build/ |
| red-fix | `2026-12-23-build-TOOL-aScopedCheck-1-red-fix-3.md`, `2026-12-23-build-TOOL-aScopedCheck-1-red-fix-2.md` and 1 more under build/ |
| widen | `2026-12-23-build-TOOL-aScopedCheck-3-widen-1.md`, `2026-12-23-build-TOOL-aScopedCheck-1-widen-3.md` and 1 more under build/ |
| research | `2026-12-23-build-TOOL-aScopedCheck-1-research-concept-tests.md` |
| logs | `2026-12-23-build-TOOL-aScopedCheck-3-1-acceptance-ledger.md`, `2026-12-23-build-TOOL-aScopedCheck-2-1-acceptance-ledger.md` and 3 more under build/ |
| open asks | `BACKLOG.md`, 2 open |
| card ref | `refs/gov/builds/aScopedCheck/card` |
<!-- /gen:build-routes -->
