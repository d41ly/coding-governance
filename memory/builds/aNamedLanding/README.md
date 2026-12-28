---
slug: aNamedLanding
opened: 2026-12-28
ids: TOOL-aNamedLanding-1 TOOL-aNamedLanding-2 TOOL-aNamedLanding-3
status: OPEN
---

# aNamedLanding — a repository names the branch its builds land on, and every reader follows it

## The problem this build exists to solve

Every gov tool takes the remote's default branch as the branch builds land on. An adopter may want the two apart: SDR's default
stays `main`, which holds no governance, and its builds land on `sdr-governance`. The unattended driver asks the remote for its
HEAD, so it refuses every run there. The offline tools follow the clone's `<remote>/HEAD`, which SDR points at its landing branch by
hand, and something on that machine puts it back to `main`: the policy then falls back, gates go red and the push hook stops
guarding the landing branch. The owner approved a declaration held on the default branch on 2026-12-28.

## Expected improvements

- An unattended run in such an adopter goes from preflight to landed on the declared branch, and the default branch does not move.
- A `<remote>/HEAD` put back to the default branch changes nothing: policy, hooks, lander and a run all use the declared branch.
- A repository that declares nothing behaves as it does today.

## Detriments if this is not built

- An adopter whose default branch is not its landing branch has no unattended runs at all.
- Each reset of the clone's pointer turns gates red until a person repairs it.

## Build-level rules

- No spec audit is declared for this build.
- Every test runs in a scratch repository. `C:/projects/sdr` is read and never written.
- The push of this repository waits for the owner. No slow suite runs without the owner's typed opt-in.
- Units build in id order: 2 and 3 use the block unit 1 lands.
- The work lands on local main, which has diverged from origin/main. The reconcile is not this build's, and each unit is checked to
  merge into both.

## Parked decisions

none

<!-- roster:units -->
<!-- /roster:units -->

<!-- gen:build-index -->
**Build status:** OPEN · 0 unit(s) · node a · opened 2026-12-28 · streams tooling
ids TOOL-aNamedLanding-1 TOOL-aNamedLanding-2 TOOL-aNamedLanding-3

<!-- gen:build-units -->
*No spec under this build carries a status header; the status above is declared in the front matter.*
<!-- /gen:build-units -->

Records: 1 bound to this build, across 1 record folder(s).

Ids no record names: none — every unit id is named by a record.

Ids no `spec-audit` record has ever named: none — every unit id has one.

Ids whose spec moved past its audited revision: none — 0 of 0 unit id(s) carry a pin.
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
| briefs | `2026-12-28-prompt-TOOL-aNamedLanding-1-brief.md` |
| card ref | `refs/gov/builds/aNamedLanding/card` |
<!-- /gen:build-routes -->
