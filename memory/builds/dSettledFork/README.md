---
slug: dSettledFork
opened: 2026-12-20
status: OPEN
ids: TOOL-dSettledFork-1 TOOL-dSettledFork-2 TOOL-dSettledFork-3 TOOL-dSettledFork-4 TOOL-dSettledFork-5 TOOL-dSettledFork-6
authorized-by: prompt
---

# dSettledFork — an unattended run settles its own forks and lands

## The problem this build exists to solve

Build dEarlyVerdict sat for about a day after its last unit, stopped on three parked questions, two of
which main or the disk already answered. One parked decision row made the whole build read `awaiting`.
Its card then named no item, so the `actions.free` guard refused every write, red fixes included. And
the close would take a held leg's green only from a bar the owner had not allowed, so the run could
only hand off. The owner answered that a run resolves every question itself and drives to its landing.
This answers ask TOOL-dEarlyVerdict-12. The prompt and the brief are recorded under `prompts/`.

## Expected improvements

- A run that meets a fork its mandate delegates picks, records the pick with its reason, and goes on.
- The few acts that still wait for the owner are one closed list, and waiting on one stops nothing else.
- A red landing bar is fixed in place, with no resume and second hand-off.
- A held leg with no allowed run lands named OWED instead of stopping the landing.

## Detriments if this is not built

- Every unattended run that parks one question stops there until the owner happens to look.
- The owner is asked to clear things the run could have decided, which the owner has said must end.

## Build-level rules

- The owner's typed refusal binds over any pick: no unit may let a run settle one.
- The pre-push hook, the lander and `tools/run-gates/run-gates.sh` are not edited here.
- The contract is edited in its templates and re-rendered; a rendered copy is never edited by hand.
- A slow suite is never started: its arms are observed by a direct check and the suite named OWED.
- Never edited here, because the live build dGradedGrowth owns them: `tools/roles/`, `tools/playbook/`
  and `tools/gate-lint/sh_hygiene.py`.
- Classification at BASE (M2): units 1 to 6 MISSING, specced from the brief under `prompts/`.
- Units 1 and 3 are disjoint and run together; 2, 4, 5 and 6 share the driver or its templates and
  run in that order after unit 1.

## Parked decisions

none

<!-- roster:units -->

| # | Unit | Mechanism |
|---|---|---|
| 1 | `TOOL-dSettledFork-1` | `--park` records the run's own pick, or the closed class that withholds the decision from it; the position engine settles a picked row, and an open row waits without stopping the build |
| 2 | `TOOL-dSettledFork-2` | the contract names the few things that wait for the owner, and the hand-off for a decision is refused where no withheld decision stands |
| 3 | `TOOL-dSettledFork-3` | at `item — none` the `actions.free` arm admits what the red-fix lane admits and the run's own records |
| 4 | `TOOL-dSettledFork-4` | the close lands a held leg a red fix names as OWED, named in the record |
| 5 | `TOOL-dSettledFork-5` | a granted suite run pays its held leg's debt, and a typed refusal of slow suites binds every grant a hook writes |
| 6 | `TOOL-dSettledFork-6` | a fixture run that parks a delegated decision reaches landing with no owner turn |
<!-- /roster:units -->

<!-- gen:build-index -->
**Build status:** OPEN · 0 unit(s) · node d · opened 2026-12-20 · streams tooling
ids TOOL-dSettledFork-1 TOOL-dSettledFork-2 TOOL-dSettledFork-3 TOOL-dSettledFork-4 TOOL-dSettledFork-5 TOOL-dSettledFork-6

<!-- gen:build-units -->
*No spec under this build carries a status header; the status above is declared in the front matter.*
<!-- /gen:build-units -->

Records: 10 bound to this build, across 2 record folder(s).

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
| run state | `RUN.md` |
| briefs | `2026-12-20-prompt-TOOL-dSettledFork-6-spec-brief.md`, `2026-12-20-prompt-TOOL-dSettledFork-5-spec-brief.md` and 7 more under prompts/ |
| disposition | `2026-12-20-build-TOOL-dSettledFork-1-disposition-1.md` |
| card ref | `refs/gov/builds/dSettledFork/card` |
<!-- /gen:build-routes -->
