---
slug: aHoistedArms
opened: 2026-11-17
ids: TOOL-aHoistedArms-1 TOOL-aHoistedArms-2 TOOL-aHoistedArms-3 TOOL-aHoistedArms-4 TOOL-aHoistedArms-5
---

# aHoistedArms — the driver suite's derived-population arms as a fast static bar leg

## The problem this build exists to solve

Three arms of `tools/unattended/unattended.test.sh` compare text only: every driver verb has a parity row, every free-text verb is in the hostile-value matrix, every conf key the driver reads is defaulted in its init block. They run inside a suite that takes 6 to 8 hours on node `a` and is never green, so a verb added without its row reds hours later at the close. Two of the three are red on main today. The prompt is in `prompts/`.

## Expected improvements

- A verb added to the driver without its parity row reds in seconds at the pass, on the pass legs.
- The hostile-value matrix drives `--record-round` and `--wake`, and the init block defaults `KEEPALIVE_INTERVAL`, so all three populations are green on main.

## Detriments if this is not built

- A missing parity row is found only by a suite run that takes hours on node `a`.
- The two populations red on main stay red, and a later verb or key slips out unseen behind them.

## Build-level rules

- **Classification (M2)**: three units, MISSING at open. Unit 1, Tier-2: the static checker, its pass leg and the suite's three copies retired in its favour. Unit 2, Tier-1: `KEEPALIVE_INTERVAL` defaulted in the driver's init block. Unit 3, Tier-1: hostile-value cases for `--record-round` and `--wake`, on the owner's answer at kickoff. Units 2 and 3 build first and concurrently, being disjoint; unit 1 builds after unit 3, both writing the suite. Unit 4, MISSING, Tier-1: the closing review round 1's three MEDIUM and one LOW, promoted as one batch (M4).
- No landing without the owner's explicit ask.
- No spec audit: not declared.

## Parked decisions

None.

<!-- roster:units -->

| # | Unit | Mechanism |
|---|---|---|
| 1 | `TOOL-aHoistedArms-1` | a static checker over the driver and its suite, run as a pass leg of the bar |
| 2 | `TOOL-aHoistedArms-2` | `KEEPALIVE_INTERVAL` defaulted in the driver's init block |
| 3 | `TOOL-aHoistedArms-3` | hostile-value matrix cases for `--record-round` and `--wake` |
| 4 | `TOOL-aHoistedArms-4` | the closing review's four minors: two refusal arms, the last parity row, the matrix floors, one padding |
| 5 | `TOOL-aHoistedArms-5` | the 22 driver-population gaps main grew since 2026-11-17: twelve parity rows and ten hostile-matrix rows |
<!-- /roster:units -->

<!-- gen:build-index -->
**Build status:** SPECCED · 5 unit(s) · node a · opened 2026-11-17 · streams tooling
ids TOOL-aHoistedArms-1 TOOL-aHoistedArms-2 TOOL-aHoistedArms-3 TOOL-aHoistedArms-4 TOOL-aHoistedArms-5

<!-- gen:build-units -->
| Unit | Order | Tier | Status | Rev | Last change |
|---|---|---|---|---|---|
| [TOOL-aHoistedArms-2 — `KEEPALIVE_INTERVAL` defaulted in the driver's init block](spec/2026-11-17-spec-TOOL-aHoistedArms-2.md) | 1 | 1 | CLOSED | rev-1 | 2026-11-17 |
| [TOOL-aHoistedArms-3 — the hostile-value matrix drives `--record-round` and `--wake`](spec/2026-11-17-spec-TOOL-aHoistedArms-3.md) | 1 | 1 | CLOSED | rev-1 | 2026-11-17 |
| [TOOL-aHoistedArms-1 — the driver's three derived populations as a static bar leg](spec/2026-11-17-spec-TOOL-aHoistedArms-1.md) | 2 | 2 | CLOSED | rev-7 | 2026-11-17 |
| [TOOL-aHoistedArms-4 — the closing review's four minors: two refusal arms, the last parity row, the matrix floors, one padding](spec/2026-11-17-spec-TOOL-aHoistedArms-4.md) | 3 | 1 | SPECCED | rev-3 | 2026-12-02 |
| [TOOL-aHoistedArms-5 — the merged driver's twelve unrowed verbs and ten undriven free-text verbs](spec/2026-12-02-spec-TOOL-aHoistedArms-5.md) | 3 | 1 | CLOSED | rev-1 | 2026-12-02 |
<!-- /gen:build-units -->

Records: 35 bound to this build, across 4 record folder(s).

Ids no record names: none — every unit id is named by a record.

Ids no `spec-audit` record has ever named: TOOL-aHoistedArms-1 TOOL-aHoistedArms-2 TOOL-aHoistedArms-3 TOOL-aHoistedArms-4 TOOL-aHoistedArms-5.

Ids whose spec moved past its audited revision: none — 0 of 5 unit id(s) carry a pin.
<!-- /gen:build-index -->

<!-- gen:build-order -->

| Step | Units | Parallel |
|---|---|---|
| 1 | `TOOL-aHoistedArms-2`, `TOOL-aHoistedArms-3` | yes |
| 2 | `TOOL-aHoistedArms-1` | no |
| 3 | `TOOL-aHoistedArms-4`, `TOOL-aHoistedArms-5` | no |

A step's `Parallel` yes means its units share an order; `doc.build-method#m6-passes-commits-parallelism` still sequences two of them whose write sets intersect at dispatch.
<!-- /gen:build-order -->

<!-- gen:build-edges -->

*This build declares no parent and no build declares it as one.*
<!-- /gen:build-edges -->

<!-- gen:build-routes -->

| Purpose | Read |
|---|---|
| the units | the units table above |
| briefs | `2026-12-02-prompt-TOOL-aHoistedArms-5-brief.md`, `2026-12-02-prompt-TOOL-aHoistedArms-5-5-builder.md` and 25 more under prompts/ |
| reviews | `2026-11-17-review-TOOL-aHoistedArms-1-implementation-diff-round1.md` (CLEAN WITH FIXES) |
| override | `2026-12-02-build-TOOL-aHoistedArms-5-override-1.md`, `2026-12-02-build-TOOL-aHoistedArms-4-override-2.md` |
| red-fix | `2026-11-17-build-TOOL-aHoistedArms-1-red-fix-3.md`, `2026-11-17-build-TOOL-aHoistedArms-1-red-fix-2.md` and 1 more under build/ |
| logs | `2026-12-02-build-TOOL-aHoistedArms-5-1-close-observations.md`, `2026-11-17-build-TOOL-aHoistedArms-1-2-close-observations.md` and 1 more under build/ |
| card ref | `refs/gov/builds/aHoistedArms/card` |
<!-- /gen:build-routes -->
