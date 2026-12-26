---
slug: aSharedRows
opened: 2026-12-26
ids: TOOL-aSharedRows-1
---

# aSharedRows — the tag index stores each extractor's rows once, whatever version wrote them

## The problem this build exists to solve

The node's shared tag index keeps a full copy of its rows for every extractor version a worktree derives. A version is a
hash of an extractor's whole import closure, so an edit to any file of that closure makes a new copy, even when no
extractor's answer changes. The copies are identical, and the file fills the drive.

## Expected improvements

- A new extractor version whose answers are the same adds bookkeeping, not a copy of the rows.
- A version whose answers differ for some files stores new rows for those files alone.
- The rows of versions no live worktree derives leave without anyone running `--gc`.

## Detriments if this is not built

- The index fills the drive of a node with many worktrees within days, and every session on it stops.

## Build-level rules

- A worktree is served only the answers its own extractor bytes gave. Sharing storage never shares an answer that differs.
- The live index file is not deleted, vacuumed or rewritten by this build. Every measurement runs on a private copy.
- The import closure and the version rule stay as they are, so a new version still parses the repository once.
- `tools/runtime/run.py` is not run: role agents are spawned from the session. No merge and no push without the owner's
  explicit ask. No slow suite runs without the owner's typed opt-in.

## Parked decisions

none

<!-- roster:units -->
<!-- /roster:units -->

<!-- gen:build-index -->
**Build status:** INPROGRESS · 1 unit(s) · node a · opened 2026-12-26 · streams tooling
ids TOOL-aSharedRows-1

<!-- gen:build-units -->
| Unit | Order | Tier | Status | Rev | Last change |
|---|---|---|---|---|---|
| [TOOL-aSharedRows-1 — the tag index stores each set of rows once, and each extractor version records which sets it is served](spec/2026-12-26-spec-TOOL-aSharedRows-1.md) | — | 2 | INPROGRESS | rev-1 | 2026-12-26 |
<!-- /gen:build-units -->

Records: 17 bound to this build, across 4 record folder(s).

Ids no record names: none — every unit id is named by a record.

Ids no `spec-audit` record has ever named: TOOL-aSharedRows-1.

Ids whose spec moved past its audited revision: none — 0 of 1 unit id(s) carry a pin.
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
| briefs | `2026-12-26-prompt-TOOL-aSharedRows-1-fold.md`, `2026-12-26-prompt-TOOL-aSharedRows-1-fix-round1.md` and 7 more under prompts/ |
| reviews | `2026-12-26-review-TOOL-aSharedRows-1-diff-review-round2.md`, `2026-12-26-review-TOOL-aSharedRows-1-diff-review-round1.md` |
| deviation | `2026-12-26-build-TOOL-aSharedRows-1-deviation-3.md`, `2026-12-26-build-TOOL-aSharedRows-1-deviation-2.md` and 1 more under build/ |
| research | `2026-12-26-build-TOOL-aSharedRows-1-research-concept-test.md`, `2026-12-26-build-TOOL-aSharedRows-1-concept-test-instruments.md` |
| logs | `2026-12-26-build-TOOL-aSharedRows-1-1-acceptance-ledger.md` |
| card ref | `refs/gov/builds/aSharedRows/card` |
<!-- /gen:build-routes -->
