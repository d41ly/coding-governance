---
slug: aDistantLatch
opened: 2026-12-27
ids: TOOL-aDistantLatch-1
---

# aDistantLatch — the role gate judges a script by the checkout that holds it

## The problem this build exists to solve

The role-gate arm of `tools/hooks/scratch-guard.js` reads one role index and one gate manifest, at the checkout root of the
payload working directory. A leg run by absolute path into another checkout of the same repository, a scratch clone or a
sibling worktree, matches no row of that manifest, so a role agent is admitted to a gate its allowlist does not name.

## Expected improvements

- A leg a role is not granted is refused wherever its script lies, by the index of the checkout that holds it.

## Detriments if this is not built

- An agent that names a gate by absolute path runs it unseen, and the arm's written limits do not say so.

## Build-level rules

- No spec audit is declared for this build.
- The build is attended. The merge into main and the push wait for the owner.
- No slow suite runs without the owner's typed opt-in.
- The branch of aLeanOrder is never touched.

## Parked decisions

none

<!-- roster:units -->
<!-- /roster:units -->

<!-- gen:build-index -->
**Build status:** INPROGRESS · 1 unit(s) · node a · opened 2026-12-27 · streams tooling
ids TOOL-aDistantLatch-1

<!-- gen:build-units -->
| Unit | Order | Tier | Status | Rev | Last change |
|---|---|---|---|---|---|
| [TOOL-aDistantLatch-1 — row G1 grades a script by the index and manifest of the checkout that holds it](spec/2026-12-27-spec-TOOL-aDistantLatch-1.md) | — | 1 | INPROGRESS | rev-1 | 2026-12-27 |
<!-- /gen:build-units -->

Records: 3 bound to this build, across 2 record folder(s).

Ids no record names: none — every unit id is named by a record.

Ids no `spec-audit` record has ever named: TOOL-aDistantLatch-1.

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
| briefs | `2026-12-27-prompt-TOOL-aDistantLatch-1-brief.md`, `2026-12-27-prompt-TOOL-aDistantLatch-1-2-spec-writer.md` and 1 more under prompts/ |
| card ref | `refs/gov/builds/aDistantLatch/card` |
<!-- /gen:build-routes -->
