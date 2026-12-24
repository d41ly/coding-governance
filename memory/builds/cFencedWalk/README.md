---
slug: cFencedWalk
opened: 2026-10-13
ids: TOOL-cFencedWalk-1 TOOL-cFencedWalk-2 TOOL-cFencedWalk-3 TOOL-cFencedWalk-4 TOOL-cFencedWalk-5 TOOL-cFencedWalk-6 TOOL-cFencedWalk-7 TOOL-cFencedWalk-8 TOOL-cFencedWalk-9 TOOL-cFencedWalk-10
---

# cFencedWalk — the gov halves of nc bIndexedHarrow's handoff: a red only the disk causes, the declared bar, and the walks that read other checkouts

## The problem this build exists to solve

NicoCares keeps its linked worktrees inside its primary tree, untracked, and on 2026-10-11 and
2026-10-13 that layout met three gov mechanisms that read the disk or the wrong bar. The run-gates
red attribution re-runs a red leg at R in a clean scratch worktree, sees green, and calls a red that
only untracked content caused OWN, so pre-push refuses a commit that is green in a clean checkout of
itself. The pre-push hook runs the bare runner whenever `GOV_GATE_CMD` is unset, even where
`.unattended.conf` declares the bar the repository actually grades with. The memory-tree scaffold
seeds `method-carriers.txt` from a `find .` that descends into nested checkouts. Item 1 of the same
handoff, `TOOL-cListedCensus-1`, landed at `2b852f5f` before this build opened.

## Expected improvements

- A red that is green at R and green at the run's own commit in a clean checkout reads ENVIRONMENT,
  says why, and lands under `INHERITED_RED=land`.
- A repository that declares `GATE_CMD` gets that bar at its pushes without restating it in
  `.githooks/gate-env.sh`.
- A scaffold run in a tree with nested checkouts seeds rows for that tree's files only.
- Every root walk in gov's `tools/` is classed as a question about the commit or about the disk.

## Detriments if this is not built

- nc's next push over a disk-walking leg is refused again for a red its commit does not carry.
- nc's attended pushes keep grading shell hygiene with no registry and land only as INHERITED.
- An adopter scaffolding from a primary tree with worktrees gets carrier rows for other checkouts.

## Build-level rules

- Four units: `-1` and `-2` are Tier 2 (the bar's attribution contract and the hook's bar choice),
  `-3` and `-4` are Tier 1. No spec audit is declared (owner, at kickoff).
- Owner rulings at kickoff: ENVIRONMENT is landable under `INHERITED_RED=land`; an unset
  `GOV_GATE_CMD` defaults to the declared `GATE_CMD`, chosen over a notice line and over an
  argv-append seam.
- Roster classification at authoring: all four MISSING, then authored this session.
- Closing review round 1: CLEAN WITH FIXES, 0 blockers, 1 high, 7 medium, 5 low, precision 0.93.
- By M4, H1 is promoted to `TOOL-cFencedWalk-7`, whose one mechanism also closes M1 and M2; the
  other minors (M3, M4, M5, L1, L2, L3) are batched into `TOOL-cFencedWalk-8`.
- The port's closing review, round 1: CLEAN WITH FIXES, 0 blockers, 0 highs; its batch is
  `TOOL-cFencedWalk-10`, built by the main loop on the owner's word.

## Parked decisions

none

<!-- roster:units -->

| # | Unit | Status | Mechanism |
|---|---|---|---|
| 1 | `TOOL-cFencedWalk-1` | CLOSED | a red leg green at R is re-run at the run's own commit in a scratch worktree; green there too reads ENVIRONMENT, landable |
| 2 | `TOOL-cFencedWalk-2` | CLOSED | an unset `GOV_GATE_CMD` defaults to the `GATE_CMD` `.unattended.conf` declares at the pushed tip, vetted as a declared bar |
| 3 | `TOOL-cFencedWalk-3` | CLOSED | the scaffold's working-tree fallback drops every path under a nested checkout, through one listing both seeds share |
| 4 | `TOOL-cFencedWalk-4` | CLOSED | the root-walk class record carries the full survey of gov's `tools/`, each hit classed |
| 7 | `TOOL-cFencedWalk-7` | CLOSED | the declared GATE_CMD is parsed, never sourced, by one reader the hook and post-merge carry byte-identical, once the runner resolves |
| 8 | `TOOL-cFencedWalk-8` | CLOSED | the round-1 minors: every reader of the landable set names ENVIRONMENT, its guards are tested, and the fixture and cost line follow |
| 10 | `TOOL-cFencedWalk-10` | CLOSED | the port's closing review: the conf reader admits plain assignments alone, and the untested branches gain arms |

<!-- /roster:units -->

<!-- gen:build-index -->
**Build status:** CLOSED · 7 unit(s) · node c · opened 2026-10-13 · streams tooling
ids TOOL-cFencedWalk-1 TOOL-cFencedWalk-2 TOOL-cFencedWalk-3 TOOL-cFencedWalk-4 TOOL-cFencedWalk-5 TOOL-cFencedWalk-6 TOOL-cFencedWalk-7 TOOL-cFencedWalk-8 TOOL-cFencedWalk-9 TOOL-cFencedWalk-10

<!-- gen:build-units -->
| Unit | Order | Tier | Status | Rev | Last change |
|---|---|---|---|---|---|
| [TOOL-cFencedWalk-1 — a red leg green at R is re-run at the run's own commit, and green there too reads ENVIRONMENT and lands](spec/2026-10-13-spec-TOOL-cFencedWalk-1.md) | — | 2 | CLOSED | rev-3 | 2026-12-22 |
| [TOOL-cFencedWalk-10 — the port's closing review: the conf reader admits plain assignments alone, three branches gain the arm they lacked, and two records say what was built](spec/2026-12-22-spec-TOOL-cFencedWalk-10.md) | — | 2 | CLOSED | rev-1 | 2026-12-22 |
| [TOOL-cFencedWalk-2 — an unset GOV_GATE_CMD defaults to the GATE_CMD the pushed tip declares, at the hook and at the post-merge bar](spec/2026-10-13-spec-TOOL-cFencedWalk-2.md) | — | 2 | CLOSED | rev-2 | 2026-12-22 |
| [TOOL-cFencedWalk-3 — the memory-tree scaffold seeds its registries from this tree's files, never from a nested checkout's](spec/2026-10-13-spec-TOOL-cFencedWalk-3.md) | — | 1 | CLOSED | rev-2 | 2026-10-13 |
| [TOOL-cFencedWalk-4 — the root-walk class record carries the full survey of gov's tools, each walk classed by the question it asks](spec/2026-10-13-spec-TOOL-cFencedWalk-4.md) | — | 1 | CLOSED | rev-2 | 2026-12-22 |
| [TOOL-cFencedWalk-7 — the declared GATE_CMD is parsed, never sourced, by one reader the hook and post-merge share, and only once the runner resolves](spec/2026-10-13-spec-TOOL-cFencedWalk-7.md) | — | 2 | CLOSED | rev-2 | 2026-12-22 |
| [TOOL-cFencedWalk-8 — the closing review's minors: every reader of the landable set names ENVIRONMENT, its two guards are tested, and the fixture and the cost line follow](spec/2026-10-13-spec-TOOL-cFencedWalk-8.md) | — | 2 | CLOSED | rev-1 | 2026-10-13 |
<!-- /gen:build-units -->

Records: 14 bound to this build, across 4 record folder(s).

Ids no record names: none — every unit id is named by a record.

Ids no `spec-audit` record has ever named: TOOL-cFencedWalk-1 TOOL-cFencedWalk-2 TOOL-cFencedWalk-3 TOOL-cFencedWalk-4 TOOL-cFencedWalk-7 TOOL-cFencedWalk-8 TOOL-cFencedWalk-10.

Ids whose spec moved past its audited revision: none — 0 of 7 unit id(s) carry a pin.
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
| briefs | `2026-12-22-prompt-TOOL-cFencedWalk-1-port-brief.md`, `2026-10-13-prompt-TOOL-cFencedWalk-1-brief.md` |
| reviews | `2026-12-22-review-TOOL-cFencedWalk-1-closing-diff-round1.md` (CLEAN WITH FIXES), `2026-10-13-review-TOOL-cFencedWalk-1-2-3-4-diff-review-round1.md` (CLEAN WITH FIXES) |
| override | `2026-12-22-build-TOOL-cFencedWalk-10-override-2.md`, `2026-12-22-build-TOOL-cFencedWalk-1-override-1.md` |
| red-fix | `2026-12-23-build-TOOL-cFencedWalk-10-red-fix-3.md`, `2026-12-23-build-TOOL-cFencedWalk-10-red-fix-2.md` and 1 more under build/ |
| widen | `2026-12-22-build-TOOL-cFencedWalk-10-widen-2.md`, `2026-12-22-build-TOOL-cFencedWalk-1-widen-1.md` |
| logs | `2026-12-23-build-TOOL-cFencedWalk-10-1-acceptance-ledger.md`, `2026-12-22-build-TOOL-cFencedWalk-1-2-port-ledger.md` and 1 more under build/ |
| open asks | `BACKLOG.md`, 3 open |
| card ref | `refs/gov/builds/cFencedWalk/card` |
<!-- /gen:build-routes -->
