---
slug: aSharedAnswer
opened: 2026-12-23
ids: TOOL-aSharedAnswer-1
---

# aSharedAnswer — one hook run asks for the landed revision once

## The problem this build exists to solve

One run of the spawn guard reads two policy keys, and each read starts `policy-shim.sh landed` to learn the same
landed revision. That shell call is the largest part of a fresh read. In a traced run it took 5.6 and 4.0 seconds
of the guard's 14.4. Under heavy load the guard passes its 30-second budget and the dispatcher refuses the agent start.

## Expected improvements

- A process that reads several policy keys over one repository looks up the landed revision once.
- The spawn guard's time falls by about one shell call.

## Detriments if this is not built

- Agent starts stay closer to the guard's budget than they need to be, and a loaded machine refuses some of them.

## Build-level rules

- The build is attended. It authorizes no unattended run, no merge and no push; the owner decides the landing.
- Its base is local `main` at `c98353bda3`, the merge of aKindredCheckout, whose reader it extends.
- No hook budget rises, no guard refuses less, and a truly stale or absent mirror still reads stale or absent.
- The shared answer lives in one process's memory. Nothing is written to disk and nothing crosses processes.
- Files this build may edit: under `tools/policy/`. A change elsewhere is a companion the bar asks for.
- The held self-test suites do not run here: the new arm is observed RED and GREEN by a direct check.
- Classification at BASE (M2): the one unit is MISSING, specced from the brief under `prompts/`.

## Parked decisions

none

<!-- roster:units -->

| Order | Unit | Mechanism |
|---|---|---|
| 1 | `TOOL-aSharedAnswer-1` | the policy mirror's reader keeps the landed revision it found for a repository for the life of its process |
<!-- /roster:units -->

<!-- gen:build-index -->
**Build status:** CLOSED · 1 unit(s) · node a · opened 2026-12-23 · streams tooling
ids TOOL-aSharedAnswer-1

<!-- gen:build-units -->
| Unit | Order | Tier | Status | Rev | Last change |
|---|---|---|---|---|---|
| [TOOL-aSharedAnswer-1 — the policy mirror's reader keeps the landed revision it found for the life of its process](spec/2026-12-23-spec-TOOL-aSharedAnswer-1.md) | 1 | 1 | CLOSED | rev-1 | 2026-12-24 |
<!-- /gen:build-units -->

Records: 12 bound to this build, across 4 record folder(s).

Ids no record names: none — every unit id is named by a record.

Ids no `spec-audit` record has ever named: TOOL-aSharedAnswer-1.

Ids whose spec moved past its audited revision: none — 0 of 1 unit id(s) carry a pin.
<!-- /gen:build-index -->

<!-- gen:build-order -->

| Step | Units | Parallel |
|---|---|---|
| 1 | `TOOL-aSharedAnswer-1` | no |

A step's `Parallel` yes means its units share an order; `doc.build-method#m6-passes-commits-parallelism` still sequences two of them whose write sets intersect at dispatch.
<!-- /gen:build-order -->

<!-- gen:build-edges -->

*This build declares no parent and no build declares it as one.*
<!-- /gen:build-edges -->

<!-- gen:build-routes -->

| Purpose | Read |
|---|---|
| the units | the units table above |
| briefs | `2026-12-24-prompt-TOOL-aSharedAnswer-1-fix-brief.md`, `2026-12-24-prompt-TOOL-aSharedAnswer-1-2-builder.md` and 6 more under prompts/ |
| reviews | `2026-12-24-review-TOOL-aSharedAnswer-1-diff-review-round1.md` (CLEAN WITH FIXES) |
| deviation | `2026-12-24-build-TOOL-aSharedAnswer-1-deviation-1.md` |
| logs | `2026-12-23-build-TOOL-aSharedAnswer-1-agent-ledger.md`, `2026-12-23-build-TOOL-aSharedAnswer-1-1-acceptance-ledger.md` |
| card ref | `refs/gov/builds/aSharedAnswer/card` |
<!-- /gen:build-routes -->
