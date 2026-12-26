---
slug: aSkippedRung
opened: 2026-12-26
status: OPEN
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
**Build status:** OPEN · 0 unit(s) · node a · opened 2026-12-26 · streams tooling
ids TOOL-aSkippedRung-1 TOOL-aSkippedRung-2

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
| briefs | `2026-12-26-prompt-TOOL-aSkippedRung-1-brief.md` |
| card ref | `refs/gov/builds/aSkippedRung/card` |
<!-- /gen:build-routes -->
