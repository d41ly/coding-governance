---
slug: aFittedClock
opened: 2026-12-27
ids: DEPL-aFittedClock-3 PLAY-aFittedClock-2 TOOL-aFittedClock-1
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
**Build status:** CLOSED · 3 unit(s) · node a · opened 2026-12-27 · streams deployer+playbook+tooling
ids DEPL-aFittedClock-3 PLAY-aFittedClock-2 TOOL-aFittedClock-1

<!-- gen:build-units -->
| Unit | Order | Tier | Status | Rev | Last change |
|---|---|---|---|---|---|
| [TOOL-aFittedClock-1 — a dispatcher entry gets the time its own event needs, and an update applies it](spec/2026-12-27-spec-TOOL-aFittedClock-1.md) | 1 | 2 | CLOSED | rev-2 | 2026-12-27 |
| [PLAY-aFittedClock-2 — the charter names a kit file at the directory this install holds it in](spec/2026-12-27-spec-PLAY-aFittedClock-2.md) | 2 | 2 | CLOSED | rev-1 | 2026-12-27 |
| [DEPL-aFittedClock-3 — the renormalize guard refuses only what was dirty before the run](spec/2026-12-27-spec-DEPL-aFittedClock-3.md) | 3 | 2 | CLOSED | rev-3 | 2026-12-27 |
<!-- /gen:build-units -->

Records: 41 bound to this build, across 4 record folder(s).

Ids no record names: none — every unit id is named by a record.

Ids no `spec-audit` record has ever named: DEPL-aFittedClock-3 PLAY-aFittedClock-2 TOOL-aFittedClock-1.

Ids whose spec moved past its audited revision: none — 0 of 3 unit id(s) carry a pin.
<!-- /gen:build-index -->

<!-- gen:build-order -->

| Step | Units | Parallel |
|---|---|---|
| 1 | `TOOL-aFittedClock-1` | no |
| 2 | `PLAY-aFittedClock-2` | no |
| 3 | `DEPL-aFittedClock-3` | no |

A step's `Parallel` yes means its units share an order; `doc.build-method#m6-passes-commits-parallelism` still sequences two of them whose write sets intersect at dispatch.
<!-- /gen:build-order -->

<!-- gen:build-edges -->

*This build declares no parent and no build declares it as one.*
<!-- /gen:build-edges -->

<!-- gen:build-routes -->

| Purpose | Read |
|---|---|
| the units | the units table above |
| briefs | `2026-12-27-prompt-TOOL-aFittedClock-1-brief.md`, `2026-12-27-prompt-TOOL-aFittedClock-1-5-builder.md` and 24 more under prompts/ |
| reviews | `2026-12-27-review-DEPL-aFittedClock-3-diff-review-round1.md` |
| deviation | `2026-12-27-build-TOOL-aFittedClock-1-deviation-2.md`, `2026-12-27-build-TOOL-aFittedClock-1-deviation-1.md` and 4 more under build/ |
| red-fix | `2026-12-27-build-TOOL-aFittedClock-1-red-fix-3.md`, `2026-12-27-build-TOOL-aFittedClock-1-red-fix-1.md` and 3 more under build/ |
| logs | `2026-12-27-build-TOOL-aFittedClock-1-1-acceptance-ledger.md`, `2026-12-27-build-PLAY-aFittedClock-2-1-acceptance-ledger.md` and 1 more under build/ |
| card ref | `refs/gov/builds/aFittedClock/card` |
<!-- /gen:build-routes -->
