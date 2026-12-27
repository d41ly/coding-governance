---
slug: aFittedClock
opened: 2026-12-27
ids: DEPL-aFittedClock-3 PLAY-aFittedClock-2 TOOL-aFittedClock-1
status: OPEN
---

# aFittedClock — a hook gets the time its packs need, a charter names installed paths, and an update knows its own writes

## The problem this build exists to solve

The SDR repository adopted gov on 2026-12-26 and met three defects that gov's own tree cannot show. Its prompt hook is cut
off before its packs' budgets run out, because the render assumes one default for every event. Its charter names harness
files at gov's directory name, which the install does not use. Its update refuses its own receipt as somebody's uncommitted
work wherever the target pins every path to LF. SDR carries hand workarounds for the first two.

## Expected improvements

- No dispatcher entry has less time than its packs' budgets, on any event, in a new install or an updated one.
- Every kit path a charter prints exists in the repository that holds the charter.
- An update or an install over a target that pins every path to LF finishes in one run.

## Detriments if this is not built

- A busy machine blocks the owner's own prompt, since a cut hook fails closed.
- An agent that follows the charter's review line calls a script that is not there.
- An adopter's first update exits 1 with a message that blames work nobody did.

## Build-level rules

- No spec audit is declared for this build.
- Every test runs in a scratch repository. `C:/projects/sdr` is read and never written.
- The merge into main and the push wait for the owner. No slow suite runs without the owner's typed opt-in.
- Units 1 and 3 both edit `tools/govkit/govkit.py`, so the units build one after another, in id order.

## Parked decisions

none

<!-- roster:units -->
<!-- /roster:units -->

<!-- gen:build-index -->
**Build status:** OPEN · 0 unit(s) · node a · opened 2026-12-27 · streams deployer+playbook+tooling
ids DEPL-aFittedClock-3 PLAY-aFittedClock-2 TOOL-aFittedClock-1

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
| briefs | `2026-12-27-prompt-TOOL-aFittedClock-1-brief.md` |
| card ref | `refs/gov/builds/aFittedClock/card` |
<!-- /gen:build-routes -->
