---
slug: aSingleRefusal
status: OPEN
opened: 2026-12-23
ids: TOOL-aSingleRefusal-1 TOOL-aSingleRefusal-2
---

# aSingleRefusal — a commit is refused once, and the red-fix limits come before the push

## The problem this build exists to solve

The review aCountedHours counted 582 failed commit attempts in two large builds, 12.2 hours in all. Each
attempt ran the whole hook and showed one reason. It also found a build that waited 13.7 hours for an
override, because the push graded its own pushed fixes by a rule the close had not shown it.

## Expected improvements

- A refused commit ends with one list of every fault its checks found.
- A stale codebase map or build index is rendered into the commit, also when the commit names paths.
- A red-fix commit over a limit never reaches the remote, and a green close means what the push means.

## Detriments if this is not built

- Every large build pays for the same repeated hook runs and can meet the same late refusal at its push.

## Build-level rules

- Two units, built one after the other: TOOL-aSingleRefusal-1, then TOOL-aSingleRefusal-2.
- The owner declared no spec audit. One closing diff review covers both units.
- The build is attended. It does not merge and does not push: the owner decides the landing.
- No change here may weaken what a hook refuses.

## Parked decisions

none

<!-- roster:units -->
| Unit | Tier | Mechanism |
|---|---|---|
| `TOOL-aSingleRefusal-1` | 2 | `.githooks/pre-commit` ends a refusal with one list of every fault, and renders the map and the index into the commit whatever its form; closes TOOL-aCountedHours-5 |
| `TOOL-aSingleRefusal-2` | 2 | the red-fix limits are graded at the commit and at every push, and the close's bar receives the push base; closes TOOL-aCountedHours-11 |
<!-- /roster:units -->

<!-- gen:build-index -->
**Build status:** OPEN · 0 unit(s) · node a · opened 2026-12-23 · streams tooling
ids TOOL-aSingleRefusal-1 TOOL-aSingleRefusal-2

<!-- gen:build-units -->
*No spec under this build carries a status header; the status above is declared in the front matter.*
<!-- /gen:build-units -->

Records: 3 bound to this build, across 2 record folder(s).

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
| briefs | `2026-12-23-prompt-TOOL-aSingleRefusal-1-brief.md` |
| research | `2026-12-23-build-TOOL-aSingleRefusal-1-research-concept-tests.md` |
| card ref | `refs/gov/builds/aSingleRefusal/card` |
<!-- /gen:build-routes -->
