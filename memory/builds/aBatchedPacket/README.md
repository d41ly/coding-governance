---
slug: aBatchedPacket
node: a
opened: 2026-11-13
streams: tooling
roster: TOOL
ids: TOOL-aBatchedPacket-1 TOOL-aBatchedPacket-2 TOOL-aBatchedPacket-3 TOOL-aBatchedPacket-4
authorized-by: prompt
---

# aBatchedPacket — a chain build's packet is rendered and checked without one git process per spec revision

## The problem this build exists to solve

A unit of a chain build run pays tens of minutes before any code is written. The packet instrument's
coverage field runs the carries instrument, which starts one `git log` per chain spec and one
`git show` per revision of it, and the coverage report reads none of what they return. The dispatch
declaration runs that same check through the spec-token checker. The measurements and the analysis
are in `build/`, and the prompt is in `prompts/`.

## Expected improvements

- A packet check or re-render of an unchanged chain takes under a minute on node `a`.
- A dispatch declaration no longer pays the packet instrument's history walk.
- Every verdict, refusal and rendered byte is the instrument's own.

## Detriments if this is not built

- Each unit of a chain build run keeps paying the walk at every re-render and every dispatch.
- A build run of 99 units spends days on overhead that produces nothing. <!-- PINNED 2026-11-14 -->

## Build-level rules

- **Classification (M2)**: one unit, MISSING at open, Tier-2: a new shipped script and a changed
  call in the spec-token checker. A second unit, Tier-2, repairs the closing review's round 1.
  A third, `TOOL-aBatchedPacket-4`, Tier-1, opened 2026-12-21, routes `--repin` through the door;
  it lands on main through `bash tools/push-main.sh`, the starting session's task being its mandate.
- The three pinned instruments under `memory/builds/dClosedLoop/build/` keep their bytes. Editing
  one is the owner's landing and re-pin, which this build files as an ask and does not take.
- `memory/builds/dDeclaredLoop/` and its run's branch are a live run's, and are not touched.
- No full bar and no unattended self-test suite while that run is live.
- No landing: the build stops at a pushed branch, since no mandate to merge was given.
- No spec audit: not declared.

## Parked decisions

None.

<!-- roster:units -->

| # | Unit | Mechanism |
|---|---|---|
| 1 | `TOOL-aBatchedPacket-1` | a front door that runs the packet instrument with its per-spec git reads answered in one process, bound to the instruments' blobs, and the spec-token checker's packet join calling it |
| 2 | `TOOL-aBatchedPacket-2` | the closing review's round 1 repaired: the suite's arms made able to fail on each read, the leg's registrations and guard, the names the lexicon grades, and the batched read under an ambient git location |
| 3 | `TOOL-aBatchedPacket-4` | the owner's `--repin` routed through the door's two reads in-process, the owner check unchanged |
<!-- /roster:units -->

<!-- gen:build-index -->
**Build status:** CLOSED · 3 unit(s) · node a · opened 2026-11-13 · streams tooling
ids TOOL-aBatchedPacket-1 TOOL-aBatchedPacket-2 TOOL-aBatchedPacket-3 TOOL-aBatchedPacket-4

<!-- gen:build-units -->
| Unit | Order | Tier | Status | Rev | Last change |
|---|---|---|---|---|---|
| [TOOL-aBatchedPacket-1 — a front door for the chain packet: the instrument's own `main`, its two per-spec reads answered in-process, bound to the instrument blobs it was read against](spec/2026-11-13-spec-TOOL-aBatchedPacket-1.md) | 1 | 2 | CLOSED | rev-1 | 2026-11-13 |
| [TOOL-aBatchedPacket-2 — the closing review's round 1 repaired: each arm of the front door's suite able to fail on the read it names, the leg's owed rows, and a parent read that declines under a foreign git location](spec/2026-11-13-spec-TOOL-aBatchedPacket-2.md) | 2 | 2 | CLOSED | rev-1 | 2026-11-14 |
| [TOOL-aBatchedPacket-4 — the owner's `--repin` routed through the door's two in-process reads, the owner check unchanged](spec/2026-12-21-spec-TOOL-aBatchedPacket-4.md) | 3 | 1 | CLOSED | rev-1 | 2026-12-21 |
<!-- /gen:build-units -->

Records: 21 bound to this build, across 4 record folder(s).

Ids no record names: none — every unit id is named by a record.

Ids no `spec-audit` record has ever named: TOOL-aBatchedPacket-1 TOOL-aBatchedPacket-2 TOOL-aBatchedPacket-4.

Ids whose spec moved past its audited revision: none — 0 of 3 unit id(s) carry a pin.
<!-- /gen:build-index -->

<!-- gen:build-order -->

| Step | Units | Parallel |
|---|---|---|
| 1 | `TOOL-aBatchedPacket-1` | no |
| 2 | `TOOL-aBatchedPacket-2` | no |
| 3 | `TOOL-aBatchedPacket-4` | no |

A step's `Parallel` yes means its units share an order; `doc.build-method#m6-passes-commits-parallelism` still sequences two of them whose write sets intersect at dispatch.
<!-- /gen:build-order -->

<!-- gen:build-edges -->

*This build declares no parent and no build declares it as one.*
<!-- /gen:build-edges -->

<!-- gen:build-routes -->

| Purpose | Read |
|---|---|
| the units | the units table above |
| briefs | `2026-12-21-prompt-TOOL-aBatchedPacket-4-brief.md`, `2026-12-21-prompt-TOOL-aBatchedPacket-4-5-builder.md` and 9 more under prompts/ |
| reviews | `2026-11-13-review-TOOL-aBatchedPacket-1-diff-review-round1.md` (CLEAN WITH FIXES) |
| deviation | `2026-12-21-build-TOOL-aBatchedPacket-4-deviation-1.md` |
| override | `2026-12-21-build-TOOL-aBatchedPacket-4-override-2.md`, `2026-11-14-build-TOOL-aBatchedPacket-2-override-1.md` |
| red-fix | `2026-11-14-build-TOOL-aBatchedPacket-2-red-fix-2.md`, `2026-11-14-build-TOOL-aBatchedPacket-1-red-fix-1.md` |
| research | `2026-11-13-build-TOOL-aBatchedPacket-1-analysis.md` |
| logs | `2026-12-21-build-TOOL-aBatchedPacket-4-1-acceptance-ledger.md`, `2026-11-14-build-TOOL-aBatchedPacket-2-1-acceptance-ledger.md` and 1 more under build/ |
| open asks | `BACKLOG.md`, 0 open |
| card ref | `refs/gov/builds/aBatchedPacket/card` |
<!-- /gen:build-routes -->
