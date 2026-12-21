---
slug: dSettledFork
opened: 2026-12-20
ids: TOOL-dSettledFork-1 TOOL-dSettledFork-2 TOOL-dSettledFork-3 TOOL-dSettledFork-4 TOOL-dSettledFork-5 TOOL-dSettledFork-6 TOOL-dSettledFork-7 TOOL-dSettledFork-8 TOOL-dSettledFork-9 TOOL-dSettledFork-10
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
| 7 | `TOOL-dSettledFork-7` | the actions.free arm judges every write target it does not drop, and the card reader says what the arm admits |
| 8 | `TOOL-dSettledFork-8` | the open-decision rule has one copy, every reader branch has an arm, and every remedy and exit list says what the verb does |
<!-- /roster:units -->

<!-- gen:build-index -->
**Build status:** CLOSED · 8 unit(s) · node d · opened 2026-12-20 · streams tooling
ids TOOL-dSettledFork-1 TOOL-dSettledFork-2 TOOL-dSettledFork-3 TOOL-dSettledFork-4 TOOL-dSettledFork-5 TOOL-dSettledFork-6 TOOL-dSettledFork-7 TOOL-dSettledFork-8 TOOL-dSettledFork-9 TOOL-dSettledFork-10

<!-- gen:build-units -->
| Unit | Order | Tier | Status | Rev | Last change |
|---|---|---|---|---|---|
| [TOOL-dSettledFork-1 — a parked decision carries the run's own pick, and an open one waits without stopping the build](spec/2026-12-20-spec-TOOL-dSettledFork-1.md) | 1 | 2 | CLOSED | rev-3 | 2026-12-20 |
| [TOOL-dSettledFork-3 — at item none, the actions.free arm admits a red fix and the run's own records](spec/2026-12-20-spec-TOOL-dSettledFork-3.md) | 1 | 2 | CLOSED | rev-2 | 2026-12-20 |
| [TOOL-dSettledFork-2 — the contract names the few things that wait for the owner, and a decision hand-off needs one of them](spec/2026-12-20-spec-TOOL-dSettledFork-2.md) | 2 | 2 | CLOSED | rev-3 | 2026-12-20 |
| [TOOL-dSettledFork-4 — the close lands a held leg a red fix names as OWED, named in the record](spec/2026-12-20-spec-TOOL-dSettledFork-4.md) | 3 | 2 | CLOSED | rev-3 | 2026-12-20 |
| [TOOL-dSettledFork-5 — a granted suite run pays its held leg, and a typed refusal of slow suites binds every grant](spec/2026-12-20-spec-TOOL-dSettledFork-5.md) | 4 | 2 | CLOSED | rev-2 | 2026-12-20 |
| [TOOL-dSettledFork-6 — a fixture run that parks a delegated decision reaches landing with no owner turn](spec/2026-12-20-spec-TOOL-dSettledFork-6.md) | 5 | 2 | CLOSED | rev-2 | 2026-12-21 |
| [TOOL-dSettledFork-7 — the actions.free arm judges every write target that names no real device, and the card reader says what the arm admits](spec/2026-12-21-spec-TOOL-dSettledFork-7.md) | 6 | 2 | CLOSED | rev-1 | 2026-12-21 |
| [TOOL-dSettledFork-8 — the open-decision rule has one copy, every reader branch has an arm, and every remedy and exit list says what the verb does](spec/2026-12-21-spec-TOOL-dSettledFork-8.md) | 6 | 2 | CLOSED | rev-2 | 2026-12-21 |
<!-- /gen:build-units -->

Records: 104 bound to this build, across 4 record folder(s).

Ids no record names: none — every unit id is named by a record.

Ids no `spec-audit` record has ever named: TOOL-dSettledFork-1 TOOL-dSettledFork-2 TOOL-dSettledFork-3 TOOL-dSettledFork-4 TOOL-dSettledFork-5 TOOL-dSettledFork-6 TOOL-dSettledFork-7 TOOL-dSettledFork-8.

Ids whose spec moved past its audited revision: none — 0 of 8 unit id(s) carry a pin.
<!-- /gen:build-index -->

<!-- gen:build-order -->

| Step | Units | Parallel |
|---|---|---|
| 1 | `TOOL-dSettledFork-1`, `TOOL-dSettledFork-3` | no |
| 2 | `TOOL-dSettledFork-2` | no |
| 3 | `TOOL-dSettledFork-4` | no |
| 4 | `TOOL-dSettledFork-5` | no |
| 5 | `TOOL-dSettledFork-6` | no |
| 6 | `TOOL-dSettledFork-7`, `TOOL-dSettledFork-8` | no |

A step's `Parallel` yes means its units share an order; `doc.build-method#m6-passes-commits-parallelism` still sequences two of them whose write sets intersect at dispatch.
<!-- /gen:build-order -->

<!-- gen:build-edges -->

*This build declares no parent and no build declares it as one.*
<!-- /gen:build-edges -->

<!-- gen:build-routes -->

| Purpose | Read |
|---|---|
| run state | `RUN.md` |
| the units | the units table above |
| briefs | `2026-12-21-prompt-TOOL-dSettledFork-8-spec-brief.md`, `2026-12-21-prompt-TOOL-dSettledFork-8-fold.md` and 28 more under prompts/ |
| reviews | `2026-12-21-review-TOOL-dSettledFork-1-closing-diff-round1.md` |
| deviation | `2026-12-21-build-TOOL-dSettledFork-8-deviation-12.md`, `2026-12-21-build-TOOL-dSettledFork-6-deviation-11.md` and 12 more under build/ |
| red-fix | `2026-12-21-build-TOOL-dSettledFork-8-red-fix-16.md`, `2026-12-21-build-TOOL-dSettledFork-8-red-fix-13.md` and 14 more under build/ |
| disposition | `2026-12-20-build-TOOL-dSettledFork-1-disposition-1.md` |
| widen | `2026-12-21-build-TOOL-dSettledFork-8-widen-20.md`, `2026-12-21-build-TOOL-dSettledFork-8-widen-19.md` and 18 more under build/ |
| leg-tail | `2026-12-21-build-TOOL-dSettledFork-1-leg-tail-7.md`, `2026-12-21-build-TOOL-dSettledFork-1-leg-tail-6.md` and 5 more under build/ |
| flake | `2026-12-21-build-TOOL-dSettledFork-1-flake-4.md`, `2026-12-21-build-TOOL-dSettledFork-1-flake-3.md` and 2 more under build/ |
| research | `2026-12-20-build-TOOL-dSettledFork-1-reuse-scout.md` |
| logs | `2026-12-21-build-TOOL-dSettledFork-8-1-acceptance-ledger.md`, `2026-12-21-build-TOOL-dSettledFork-7-1-acceptance-ledger.md` and 8 more under build/ |
| open asks | `BACKLOG.md`, 2 open |
| card ref | `refs/gov/builds/dSettledFork/card` |
<!-- /gen:build-routes -->
