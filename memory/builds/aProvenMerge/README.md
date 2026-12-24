---
slug: aProvenMerge
opened: 2026-12-24
ids: TOOL-aProvenMerge-1 TOOL-aProvenMerge-2
---

# aProvenMerge — a merge earns its build's name by its content

## The problem this build exists to solve

`push-main.sh --carry` lists the commits a landing would publish and refuses one that belongs to another build. A merge
whose subject names this build, or whose changed folder is this build's, is taken at its word. So such a merge can undo
or carry another build's work, and the landing publishes it.

## Expected improvements

- A merge that names this build and carries another build's content is refused before the push.
- A build's own ordinary merge still lands.

## Detriments if this is not built

- One wrong merge can revert what another build landed, and the lander says it is fine.

## Build-level rules

- The owner chose how much hand-editing such a merge may hold: "Conflicted files too". The merge may differ from git's own
  in the build's own folder, in generated files, and in files git reported a conflict in, unless they are in another
  build's folder.
- Every test runs in a scratch repository against a scratch remote. Nothing is pushed to this repository's origin.
- The merge into main and the push wait for the owner. No slow suite runs without the owner's typed opt-in.

## Parked decisions

none

<!-- roster:units -->
<!-- /roster:units -->

<!-- gen:build-index -->
**Build status:** SPECCED · 2 unit(s) · node a · opened 2026-12-24 · streams tooling
ids TOOL-aProvenMerge-1 TOOL-aProvenMerge-2

<!-- gen:build-units -->
| Unit | Order | Tier | Status | Rev | Last change |
|---|---|---|---|---|---|
| [TOOL-aProvenMerge-1 — the carry check credits a named merge only when its content is this build's](spec/2026-12-24-spec-TOOL-aProvenMerge-1.md) | — | 1 | CLOSED | rev-2 | 2026-12-24 |
| [TOOL-aProvenMerge-2 — a commit that takes another build's file away is that build's](spec/2026-12-24-spec-TOOL-aProvenMerge-2.md) | — | 1 | SPECCED | rev-1 | 2026-12-24 |
<!-- /gen:build-units -->

Records: 30 bound to this build, across 4 record folder(s).

Ids no record names: none — every unit id is named by a record.

Ids no `spec-audit` record has ever named: TOOL-aProvenMerge-1 TOOL-aProvenMerge-2.

Ids whose spec moved past its audited revision: none — 0 of 2 unit id(s) carry a pin.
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
| briefs | `2026-12-24-prompt-TOOL-aProvenMerge-2-brief.md`, `2026-12-24-prompt-TOOL-aProvenMerge-2-4-builder.md` and 13 more under prompts/ |
| reviews | `2026-12-24-review-TOOL-aProvenMerge-1-diff-review-round1.md` (CLEAN WITH FIXES) |
| deviation | `2026-12-24-build-TOOL-aProvenMerge-1-deviation-6.md`, `2026-12-24-build-TOOL-aProvenMerge-1-deviation-5.md` and 4 more under build/ |
| widen | `2026-12-24-build-TOOL-aProvenMerge-2-widen-3.md`, `2026-12-24-build-TOOL-aProvenMerge-1-widen-2.md` and 1 more under build/ |
| research | `2026-12-24-build-TOOL-aProvenMerge-2-research-concept-test.md`, `2026-12-24-build-TOOL-aProvenMerge-1-research-concept-test.md` and 1 more under build/ |
| logs | `2026-12-24-build-TOOL-aProvenMerge-2-1-acceptance-ledger.md`, `2026-12-24-build-TOOL-aProvenMerge-1-1-acceptance-ledger.md` |
| card ref | `refs/gov/builds/aProvenMerge/card` |
<!-- /gen:build-routes -->
