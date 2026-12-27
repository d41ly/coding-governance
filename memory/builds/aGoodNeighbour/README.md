---
slug: aGoodNeighbour
slug-grammar: words=1-3 style=humorous date=none
opened: 2026-12-27
ids: TOOL-aGoodNeighbour-1
authorized-by: prompt
---

# aGoodNeighbour — a build of the tag index no longer deletes the rows another live worktree uses

## The problem this build exists to solve

Every worktree of a clone shares one tag index. A build that adds an extractor version deletes the versions no live
worktree derives, and it works out another worktree's versions with its own memory-tree directory. Where that worktree's
memory-tree modules differ, or only sort differently against the mixed paths, the answer is a version the worktree never
stored, so its real rows are deleted and its next read parses the whole repository again. It was filed as the ask
`TOOL-aProppedDoor-14`.

## Expected improvements

- Two live worktrees with different memory-tree modules build in turn, and neither loses its rows.
- The `recall floor` check stays inside its ceiling while other sessions build.
- The rows of a version no live worktree derives still leave with the build that adds one.

## Detriments if this is not built

- Any session's merge bar can time out on an index another session deleted.
- Each new worktree makes it likelier, since every build that adds a version collects.

## Build-level rules

- The version a kit gives its own worktree's files does not move. A worktree that takes this build parses its tree once,
  because `tag_index.py` itself changed, as after any edit of it.
- A worktree that cannot be read still stops the collection, by name.
- The live index under `.git/gov/` is never deleted, vacuumed or collected by hand here. Tests run in fixture repositories.
- The files and the branch of the worktree `ecstatic-merkle-4777b5` are not touched.

## Parked decisions

none

<!-- roster:units -->

| # | Unit | Mechanism |
|---|---|---|
| 1 | `TOOL-aGoodNeighbour-1` | the version of an extractor is derived from the kit its registry sits in: that worktree's own memory-tree directory for the import closure, and its own modules, with the running kit standing in only where the registry's directory holds no kit |
<!-- /roster:units -->

<!-- gen:build-index -->
**Build status:** CLOSED · 1 unit(s) · node a · opened 2026-12-27 · streams tooling
ids TOOL-aGoodNeighbour-1

<!-- gen:build-units -->
| Unit | Order | Tier | Status | Rev | Last change |
|---|---|---|---|---|---|
| [TOOL-aGoodNeighbour-1 — an extractor's version is derived from the kit its registry sits in](spec/2026-12-27-spec-TOOL-aGoodNeighbour-1.md) | — | 2 | CLOSED | rev-3 | 2026-12-27 |
<!-- /gen:build-units -->

Records: 25 bound to this build, across 4 record folder(s).

Ids no record names: none — every unit id is named by a record.

Ids no `spec-audit` record has ever named: TOOL-aGoodNeighbour-1.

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
| run state | `RUN.md` |
| the units | the units table above |
| briefs | `2026-12-27-prompt-TOOL-aGoodNeighbour-1-fold.md`, `2026-12-27-prompt-TOOL-aGoodNeighbour-1-build-brief.md` and 11 more under prompts/ |
| reviews | `2026-12-27-review-TOOL-aGoodNeighbour-1-diff-review-round1.md` |
| deviation | `2026-12-27-build-TOOL-aGoodNeighbour-1-deviation-3.md`, `2026-12-27-build-TOOL-aGoodNeighbour-1-deviation-2.md` and 1 more under build/ |
| leg-tail | `2026-12-28-build-TOOL-aGoodNeighbour-1-leg-tail-1.md` |
| flake | `2026-12-28-build-TOOL-aGoodNeighbour-1-flake-2.md`, `2026-12-28-build-TOOL-aGoodNeighbour-1-flake-1.md` |
| research | `2026-12-27-build-TOOL-aGoodNeighbour-1-reuse-scout.md`, `2026-12-27-build-TOOL-aGoodNeighbour-1-research-live-versions.md` |
| logs | `2026-12-27-build-TOOL-aGoodNeighbour-1-runlog-cf7dde70.md`, `2026-12-27-build-TOOL-aGoodNeighbour-1-runlog-8bd4d729.md` and 1 more under build/ |
| card ref | `refs/gov/builds/aGoodNeighbour/card` |
<!-- /gen:build-routes -->
