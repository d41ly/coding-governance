---
slug: aHoistedArms
node: a
opened: 2026-11-17
streams: tooling
roster: TOOL
status: OPEN
ids: TOOL-aHoistedArms-1 TOOL-aHoistedArms-2 TOOL-aHoistedArms-3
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

- **Classification (M2)**: three units, MISSING at open. Unit 1, Tier-2: the static checker, its pass leg and the suite's three copies retired in its favour. Unit 2, Tier-1: `KEEPALIVE_INTERVAL` defaulted in the driver's init block. Unit 3, Tier-1: hostile-value cases for `--record-round` and `--wake`, on the owner's answer at kickoff. Units 2 and 3 build first and concurrently, being disjoint; unit 1 builds after unit 3, both writing the suite.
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
<!-- /roster:units -->

<!-- gen:build-index -->
**Build status:** OPEN · 0 unit(s) · node a · opened 2026-11-17 · streams tooling
ids TOOL-aHoistedArms-1 TOOL-aHoistedArms-2 TOOL-aHoistedArms-3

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
