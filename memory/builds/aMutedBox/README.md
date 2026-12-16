---
slug: aMutedBox
opened: 2026-12-15
ids: TOOL-aMutedBox-1 TOOL-aMutedBox-2
---

# aMutedBox — the gate-guard refuses a blocking wrap_up question from a run's leaseholder

## The problem this build exists to solve

`tools/unattended/gate-guard.js` refuses an `AskUserQuestion` call from the session holding a
non-terminal unattended run's lease, because a run never asks (`doc.build-method#m10-if-the-run-is-unattended`). The desktop app
also offers `mcp__ccd_turn__wrap_up`, whose `ask` field with `blocked: true` puts a blocking
question to the owner. That tool matches no hook, so the dLinkedLibrary run asked the owner twice on
2026-12-14/15 through it and stalled until they came back.

## Expected improvements

- A leaseholder's wrap_up carrying a non-empty `ask` or `blocked: true` is refused with the park
  route, the same deny an `AskUserQuestion` gets; a recap-only wrap_up still passes.
- The hook matcher and the guard's tool lists cannot drift: a suite arm compares them.

## Detriments if this is not built

- Every unattended run on the desktop app can stall on an owner question the guard was built to
  refuse.

## Build-level rules

- Owner go, 2026-12-15, through the dLinkedLibrary run's session, which started this one: "Build a
  fix so an unattended run cannot ask the owner a question through the desktop app's end-of-turn
  box." The settings matcher change is approved by that ask.

- Owner go for unit 2, 2026-12-15, in this session: "build the tools/runlog/extract.py follow-up."

## Parked decisions

None.

<!-- roster:units -->

| # | Unit | Mechanism |
|---|---|---|
| 1 | `TOOL-aMutedBox-1` | the question arm reads a declared list of question-bearing tools, wrap_up gated on `ask`/`blocked` |
| 2 | `TOOL-aMutedBox-2` | the runlog classifier counts a wrap_up that asks as an `ask` call |
<!-- /roster:units -->

<!-- gen:build-index -->
**Build status:** CLOSED · 2 unit(s) · node a · opened 2026-12-15 · streams tooling
ids TOOL-aMutedBox-1 TOOL-aMutedBox-2

<!-- gen:build-units -->
| Unit | Order | Tier | Status | Rev | Last change |
|---|---|---|---|---|---|
| [TOOL-aMutedBox-1 — the gate-guard refuses a blocking wrap_up question from a run's leaseholder](spec/2026-12-15-spec-TOOL-aMutedBox-1.md) | 1 | 1 | CLOSED | rev-1 | 2026-12-15 |
| [TOOL-aMutedBox-2 — the runlog classifier classes a wrap_up that asks the owner as ask](spec/2026-12-15-spec-TOOL-aMutedBox-2.md) | 2 | 1 | CLOSED | rev-1 | 2026-12-15 |
<!-- /gen:build-units -->

Records: 12 bound to this build, across 3 record folder(s).

Ids no record names: none — every unit id is named by a record.

Ids no `spec-audit` record has ever named: TOOL-aMutedBox-1 TOOL-aMutedBox-2.

Ids whose spec moved past its audited revision: none — 0 of 2 unit id(s) carry a pin.
<!-- /gen:build-index -->

<!-- gen:build-order -->

| Step | Units | Parallel |
|---|---|---|
| 1 | `TOOL-aMutedBox-1` | no |
| 2 | `TOOL-aMutedBox-2` | no |

A step's `Parallel` yes means its units share an order; `doc.build-method#m6-passes-commits-parallelism` still sequences two of them whose write sets intersect at dispatch.
<!-- /gen:build-order -->

<!-- gen:build-edges -->

*This build declares no parent and no build declares it as one.*
<!-- /gen:build-edges -->

<!-- gen:build-routes -->

| Purpose | Read |
|---|---|
| the units | the units table above |
| briefs | `2026-12-15-prompt-TOOL-aMutedBox-2-brief.md`, `2026-12-15-prompt-TOOL-aMutedBox-2-4-builder.md` and 9 more under prompts/ |
| override | `2026-12-16-build-TOOL-aMutedBox-2-override-1.md` |
| card ref | `refs/gov/builds/aMutedBox/card` |
<!-- /gen:build-routes -->
