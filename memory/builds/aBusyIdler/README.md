---
slug: aBusyIdler
opened: 2026-12-23
ids: TOOL-aBusyIdler-1 TOOL-aBusyIdler-2 TOOL-aBusyIdler-3 TOOL-aBusyIdler-4 TOOL-aBusyIdler-5 TOOL-aBusyIdler-6
authorized-by: prompt
status: OPEN
---

# aBusyIdler — an unattended build spends its time on work, not on waiting

## The problem this build exists to solve

Two units of `dFurnishedOrders` took 5 h 39 min on 2026-12-23, and agents worked for about 1 h 56 min
of it. The rest went to stale specs, spawn-guard timeouts, driver verbs, merges and machine load. The
request and its figures are under `prompts/`.

## Expected improvements

- Each item carries a before figure measured by one instrument, and an after figure once built.
- A unit with nothing left to build closes on its observed acceptance ledger without a builder.
- The guard, the wake, the dispatch and the merge start fewer processes for the same refusals.

## Detriments if this is not built

- About two thirds of an unattended build's wall time stays waiting.
- Every session on the node pays for the process starts of the others.

## Build-level rules

- **Stage 1 only**: measure, report and spec. No product code until the owner picks which units to build.
- This folder authorizes no unattended run, no merge and no push.
- Units touching `tools/unattended/`, `tools/roles/`, `tools/workflows/` or `tools/hooks/` build only on a main that holds `dFurnishedOrders`.
- No budget is raised, no timeout passes, and no refusal or rule is dropped.
- Slow self-test suites are named owed: the owner has not typed `slow suites:`.

## Parked decisions

- which units to build, for the owner, once the stage-1 report ranks them

<!-- roster:units -->

| # | Unit | Mechanism |
|---|---|---|
| 1 | `TOOL-aBusyIdler-1` | remaining specs are triaged against landed code before any rewrite or builder |
| 2 | `TOOL-aBusyIdler-2` | the spawn guard reads each fact once per call |
| 3 | `TOOL-aBusyIdler-3` | a wake over an aged claim with work in flight renews by beat |
| 4 | `TOOL-aBusyIdler-4` | one dispatch call declares several units over one whole-tree read |
| 5 | `TOOL-aBusyIdler-5` | disjoint sibling pass trees merge under one run of the hooks |
| 6 | `TOOL-aBusyIdler-6` | heavy gate runs queue across sessions by processor load |
<!-- /roster:units -->

<!-- gen:build-index -->
**Build status:** OPEN · 0 unit(s) · node a · opened 2026-12-23 · streams tooling
ids TOOL-aBusyIdler-1 TOOL-aBusyIdler-2 TOOL-aBusyIdler-3 TOOL-aBusyIdler-4 TOOL-aBusyIdler-5 TOOL-aBusyIdler-6

<!-- gen:build-units -->
*No spec under this build carries a status header; the status above is declared in the front matter.*
<!-- /gen:build-units -->

Records: 8 bound to this build, across 2 record folder(s).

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
| briefs | `2026-12-23-prompt-TOOL-aBusyIdler-5-1-prompt-writer.md`, `2026-12-23-prompt-TOOL-aBusyIdler-3-2-researcher.md` and 6 more under prompts/ |
| card ref | `refs/gov/builds/aBusyIdler/card` |
<!-- /gen:build-routes -->
