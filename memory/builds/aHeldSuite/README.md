---
slug: aHeldSuite
opened: 2026-11-28
ids: TOOL-aHeldSuite-1
status: OPEN
---

# aHeldSuite — the codebase-map and drift-audit held self-tests green again

## The problem this build exists to solve

Two kit self-tests the bar holds fail when run directly at `origin/main` 9dcc07a99. `tools/codebase-map/selftest.py`
reds four arms and `tools/drift-audit/selftest.py` reds four waiver arms, then dies on a `FileExistsError`. No bar
runs them unless `GATE_SELFTESTS=1`, so each red has stood since the commit that caused it: 3b9d71f75, 9cb93347d and
3a7a51471.

## Expected improvements

- Both suites exit 0 run directly.
- Each red is fixed at its cause and recorded under the unit that caused it.

## Detriments if this is not built

- A kit change that breaks either suite is invisible, because the suite is already red.
- The drift-audit suite stops at `asksignals`, so every arm after it is never run.

## Build-level rules

- Classification (M2): TOOL-aHeldSuite-1 MISSING at open, specced by the spec-writer role.
- Attended, opened by a session another session started; the owner's go is in the brief.
- Every fix commit carries a `Red-fix:` trailer naming its leg, and each gets a red-fix record under the causing unit.
- `tools/loop/position.py`, `tools/memory-tree/routed_commits.py` and `tools/policy/` are not written here.
- No spec audit: the README declares none and a Tier-1 unit asks none.

## Parked decisions

none

<!-- roster:units -->

| # | Unit | Mechanism |
|---|---|---|
| 1 | `TOOL-aHeldSuite-1` | the two held self-tests' reds, each fixed at its cause: one kit line and three fixture repairs |
<!-- /roster:units -->

<!-- gen:build-index -->
**Build status:** OPEN · 0 unit(s) · node a · opened 2026-11-28 · streams tooling
ids TOOL-aHeldSuite-1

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
| briefs | `2026-11-28-prompt-TOOL-aHeldSuite-1-brief.md` |
| card ref | `refs/gov/builds/aHeldSuite/card` |
<!-- /gen:build-routes -->
