---
slug: aSkippedRung
opened: 2026-12-26
ids: TOOL-aSkippedRung-1 TOOL-aSkippedRung-2
---

# aSkippedRung — a default install's update and wiring check finish clean

## The problem this build exists to solve

An adopter that installs the default kits gets `runtime` and not `unattended`. Its `govkit update --write` always stops at
the upgrade step `runtime/unattended-hooks-to-packs`, which moves hooks of the kit it does not have. The step asks a person
to run it by hand, and by hand it refuses for the same reason, so no later update of that adopter can finish. In the same
adopter `check-wiring.sh --check` prints 15 false `UNWIRED packs` lines, about refusal rules the sources do hold. Both were
found on 2026-12-26 while the SDR repository adopted gov at ac1974b5.

## Expected improvements

- An adopter without the `unattended` kit updates to the end with no step left for a person.
- A default install's wiring check reports only what is not wired.

## Detriments if this is not built

- Every default adopter is stuck at its first update, with an instruction that cannot be followed.
- Fifteen false lines on every check teach a reader to ignore the true ones.

## Build-level rules

- No spec audit is declared for this build.
- Every test runs in a scratch repository. `C:/projects/sdr` is read and never written.
- The merge into main and the push wait for the owner. No slow suite runs without the owner's typed opt-in.

## Parked decisions

none

<!-- roster:units -->
<!-- /roster:units -->

<!-- gen:build-index -->
**Build status:** CLOSED · 2 unit(s) · node a · opened 2026-12-26 · streams tooling
ids TOOL-aSkippedRung-1 TOOL-aSkippedRung-2

<!-- gen:build-units -->
| Unit | Order | Tier | Status | Rev | Last change |
|---|---|---|---|---|---|
| [TOOL-aSkippedRung-1 — an upgrade step declares the kit it needs, and the walk owes it only where the receipt claims that kit](spec/2026-12-26-spec-TOOL-aSkippedRung-1.md) | 1 | 2 | CLOSED | rev-2 | 2026-12-27 |
| [TOOL-aSkippedRung-2 — the wiring check reads a rule a source composes into its rule line](spec/2026-12-26-spec-TOOL-aSkippedRung-2.md) | 1 | 2 | CLOSED | rev-2 | 2026-12-27 |
<!-- /gen:build-units -->

Records: 29 bound to this build, across 4 record folder(s).

Ids no record names: none — every unit id is named by a record.

Ids no `spec-audit` record has ever named: TOOL-aSkippedRung-1 TOOL-aSkippedRung-2.

Ids whose spec moved past its audited revision: none — 0 of 2 unit id(s) carry a pin.
<!-- /gen:build-index -->

<!-- gen:build-order -->

| Step | Units | Parallel |
|---|---|---|
| 1 | `TOOL-aSkippedRung-1`, `TOOL-aSkippedRung-2` | no |

A step's `Parallel` yes means its units share an order; `doc.build-method#m6-passes-commits-parallelism` still sequences two of them whose write sets intersect at dispatch.
<!-- /gen:build-order -->

<!-- gen:build-edges -->

*This build declares no parent and no build declares it as one.*
<!-- /gen:build-edges -->

<!-- gen:build-routes -->

| Purpose | Read |
|---|---|
| the units | the units table above |
| briefs | `2026-12-27-prompt-TOOL-aSkippedRung-2-fold.md`, `2026-12-27-prompt-TOOL-aSkippedRung-2-4-spec-writer.md` and 17 more under prompts/ |
| reviews | `2026-12-27-review-TOOL-aSkippedRung-1-diff-review-round1.md` |
| deviation | `2026-12-27-build-TOOL-aSkippedRung-2-deviation-3.md`, `2026-12-26-build-TOOL-aSkippedRung-2-deviation-2.md` and 3 more under build/ |
| widen | `2026-12-27-build-TOOL-aSkippedRung-2-widen-2.md`, `2026-12-26-build-TOOL-aSkippedRung-2-widen-1.md` |
| logs | `2026-12-26-build-TOOL-aSkippedRung-2-1-acceptance-ledger.md`, `2026-12-26-build-TOOL-aSkippedRung-1-1-acceptance-ledger.md` |
| card ref | `refs/gov/builds/aSkippedRung/card` |
<!-- /gen:build-routes -->
