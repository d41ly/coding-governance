---
slug: aFaithfulMirror
opened: 2026-12-27
ids: TOOL-aFaithfulMirror-1
---

# aFaithfulMirror — a worktree reads another's extractor versions exactly as that one derives them

## The problem this build exists to solve

Every worktree of a node shares one tag index. A build that adds an extractor version deletes the rows of each version
no live worktree derives. It works out what another worktree derives with its own copy of memory-tree and with an order
taken from absolute paths, so the answer is often wrong, and the rows it deletes are in use. On 2026-12-27 one worktree
answered wrongly for every extractor of 18 of the node's 23 worktrees. Each of them then parses the repository
again, for minutes, and hooks with a budget of seconds refuse the work they guard.

## Expected improvements

- A build that adds a version leaves the rows of every live worktree in place.
- A worktree parses the repository once per version of its own, and not once per neighbour's build.

## Detriments if this is not built

- Worktrees go on deleting each other's rows. Renders take many minutes and agent spawns are refused.

## Build-level rules

- No test, probe or measurement opens the node's live index for writing. A plant builds its own scratch repository.
- No worktree but this build's own is written. Reading another's files is allowed.
- `tools/runtime/run.py` is not run: role agents are spawned from the session. No spec audit is declared.
- No push. The merge into main waits for an explicit ask. No slow suite runs without the owner's typed opt-in.

## Parked decisions

none

<!-- roster:units -->
<!-- /roster:units -->

<!-- gen:build-index -->
**Build status:** CLOSED · 1 unit(s) · node a · opened 2026-12-27 · streams tooling
ids TOOL-aFaithfulMirror-1

<!-- gen:build-units -->
| Unit | Order | Tier | Status | Rev | Last change |
|---|---|---|---|---|---|
| [TOOL-aFaithfulMirror-1 — a worktree derives another's extractor versions exactly as that one derives its own](spec/2026-12-27-spec-TOOL-aFaithfulMirror-1.md) | — | 2 | CLOSED | rev-3 | 2026-12-28 |
<!-- /gen:build-units -->

Records: 29 bound to this build, across 4 record folder(s).

Ids no record names: none — every unit id is named by a record.

Ids no `spec-audit` record has ever named: TOOL-aFaithfulMirror-1.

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
| briefs | `2026-12-28-prompt-TOOL-aFaithfulMirror-1-fold-join.md`, `2026-12-28-prompt-TOOL-aFaithfulMirror-1-2-spec-writer.md` and 15 more under prompts/ |
| reviews | `2026-12-27-review-TOOL-aFaithfulMirror-1-diff-review-round3.md`, `2026-12-27-review-TOOL-aFaithfulMirror-1-diff-review-round2.md` and 1 more under reviews/ |
| deviation | `2026-12-28-build-TOOL-aFaithfulMirror-1-deviation-5.md`, `2026-12-27-build-TOOL-aFaithfulMirror-1-deviation-4.md` and 3 more under build/ |
| red-fix | `2026-12-27-build-TOOL-aFaithfulMirror-1-red-fix-1.md` |
| research | `2026-12-27-build-TOOL-aFaithfulMirror-1-research-live-worktrees.md`, `2026-12-27-build-TOOL-aFaithfulMirror-1-live-worktrees-instruments.md` |
| logs | `2026-12-27-build-TOOL-aFaithfulMirror-1-1-acceptance-ledger.md` |
| card ref | `refs/gov/builds/aFaithfulMirror/card` |
<!-- /gen:build-routes -->
