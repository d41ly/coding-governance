---
slug: dClosedLoop
node: d
opened: 2026-10-14
streams: playbook+kickoff+tooling+deployer
roster: PLAY
ids: PLAY-dClosedLoop-1 PLAY-dClosedLoop-2 PLAY-dClosedLoop-3 PLAY-dClosedLoop-4 PLAY-dClosedLoop-5 PLAY-dClosedLoop-6 PLAY-dClosedLoop-7 PLAY-dClosedLoop-8 PLAY-dClosedLoop-9 PLAY-dClosedLoop-10 PLAY-dClosedLoop-11 PLAY-dClosedLoop-12 PLAY-dClosedLoop-13 PLAY-dClosedLoop-14 PLAY-dClosedLoop-15 PLAY-dClosedLoop-16 PLAY-dClosedLoop-17 PLAY-dClosedLoop-18 PLAY-dClosedLoop-19 PLAY-dClosedLoop-20 PLAY-dClosedLoop-21 PLAY-dClosedLoop-22 PLAY-dClosedLoop-23 PLAY-dClosedLoop-24 PLAY-dClosedLoop-25 PLAY-dClosedLoop-26 PLAY-dClosedLoop-27 PLAY-dClosedLoop-28 PLAY-dClosedLoop-29 PLAY-dClosedLoop-30 PLAY-dClosedLoop-31 PLAY-dClosedLoop-32 PLAY-dClosedLoop-33 PLAY-dClosedLoop-34 PLAY-dClosedLoop-35 PLAY-dClosedLoop-36 PLAY-dClosedLoop-37 PLAY-dClosedLoop-38 PLAY-dClosedLoop-39 PLAY-dClosedLoop-40 PLAY-dClosedLoop-41 PLAY-dClosedLoop-1001 PLAY-dClosedLoop-1002 PLAY-dClosedLoop-1003 PLAY-dClosedLoop-1004 PLAY-dClosedLoop-1005 TOOL-dClosedLoop-1 TOOL-dClosedLoop-2 TOOL-dClosedLoop-3 TOOL-dClosedLoop-4 TOOL-dClosedLoop-5
spec-audit: 2026-10-14
authorized-by: prompt
---

# dClosedLoop — gov re-architected onto one lifecycle loop: Plan, Design, Build, Test, Deploy, Maintain, with Review at any stage

## The problem this build exists to solve

Gov governs agentic, multi-node development through 17 kits, 140 gate legs, nine role agents and
about 600 KB of protocol, organised by mechanism and by id family rather than by the lifecycle a
governed repository runs. Nothing states what each stage of that lifecycle takes in, produces and
proves, so handoffs between stages are implicit, some stages have no contract at all, and records
accrete faster than anything drains them: 24 non-terminal builds, 20 of them dormant, and 521 live
asks, 435 of them unlabelled. The owner's prompt is recorded verbatim under `prompts/`.

## Expected improvements

- One ratified architecture stating every stage's entry and exit contract, artifacts, roles, gates
  and Review trigger, once.
- A gap register naming every distance between today's product and that architecture.
- An ordered chain of builds, one per stage plus a convergence build, each owning its gaps.

## Detriments if this is not built

- Each new kit or rule lands wherever its author's mechanism fits, and the loop stays implicit.
- Stages with no contract, such as deploying and maintaining a governed product, stay ungoverned.
- Records and asks keep accreting, because no stage owns draining them.

## Build-level rules

- A design build: it writes no product code. Every change to `tools/`, `skills/`, the template or
  the runbook is a unit of a chain build.
- One spec, `PLAY-dClosedLoop-1`, carries the architecture and the chain plan. A spec writer writes
  it from the ratified decisions, and the declared spec audit runs before any chain build opens.
- Research runs as role agents, one question each; their returns are recorded under `build/`
  beside the spec they serve.
- Chain builds open with a README and a planned unit roster only; their own sessions write their
  specs (owner, 2026-10-14).
- Mapping the non-terminal builds onto the chain is a recommendation: no existing build or ask
  changes status here.
- The chain counts on no build outside it (owner, 2026-10-14): what the design needs, a chain build
  builds; a live build sharing a subject finishes on its own track and is reconciled at the merge,
  never waited on.

## Parked decisions

- **Closing reviews owed:** none through `6ba4eaaa1`. The pair the owner asked for on 2026-10-19, "run the
  review pair on the 11 commits, medium effort", covered the parked debt, and its 35 defects are folded
  (`build/2026-10-19-build-PLAY-dClosedLoop-1-parked-debt-reviews-compared.md`). That fold is unreviewed, and
  `review_debt.py` counts it until a closing review covers it.

<!-- roster:units -->

| # | Unit | Mechanism |
|---|---|---|
| 1 | `PLAY-dClosedLoop-1` | design: the architecture and the chain plan, one spec written from the ratified decisions, then the declared audit |
<!-- /roster:units -->

<!-- gen:build-index -->
**Build status:** INPROGRESS · 4 unit(s) · node d · opened 2026-10-14 · streams playbook+tooling
ids PLAY-dClosedLoop-1 PLAY-dClosedLoop-2 PLAY-dClosedLoop-3 PLAY-dClosedLoop-4 PLAY-dClosedLoop-5 PLAY-dClosedLoop-6 PLAY-dClosedLoop-7 PLAY-dClosedLoop-8 PLAY-dClosedLoop-9 PLAY-dClosedLoop-10 PLAY-dClosedLoop-11 PLAY-dClosedLoop-12 PLAY-dClosedLoop-13 PLAY-dClosedLoop-14 PLAY-dClosedLoop-15
ids PLAY-dClosedLoop-16 PLAY-dClosedLoop-17 PLAY-dClosedLoop-18 PLAY-dClosedLoop-19 PLAY-dClosedLoop-20 PLAY-dClosedLoop-21 PLAY-dClosedLoop-22 PLAY-dClosedLoop-23 PLAY-dClosedLoop-24 PLAY-dClosedLoop-25 PLAY-dClosedLoop-26 PLAY-dClosedLoop-27 PLAY-dClosedLoop-28 PLAY-dClosedLoop-29
ids PLAY-dClosedLoop-30 PLAY-dClosedLoop-31 PLAY-dClosedLoop-32 PLAY-dClosedLoop-33 PLAY-dClosedLoop-34 PLAY-dClosedLoop-35 PLAY-dClosedLoop-36 PLAY-dClosedLoop-37 PLAY-dClosedLoop-38 PLAY-dClosedLoop-39 PLAY-dClosedLoop-40 PLAY-dClosedLoop-41 PLAY-dClosedLoop-1001 PLAY-dClosedLoop-1002
ids PLAY-dClosedLoop-1003 PLAY-dClosedLoop-1004 PLAY-dClosedLoop-1005 TOOL-dClosedLoop-1 TOOL-dClosedLoop-2 TOOL-dClosedLoop-3 TOOL-dClosedLoop-4 TOOL-dClosedLoop-5

<!-- gen:build-units -->
| Unit | Order | Tier | Status | Rev | Last change |
|---|---|---|---|---|---|
| [PLAY-dClosedLoop-1 — the architecture and the chain plan for gov's one lifecycle loop](spec/2026-10-20-spec-PLAY-dClosedLoop-1.md) | — | 2 | INPROGRESS | rev-4 | 2026-10-21 |
| [PLAY-dClosedLoop-40 — the departures instrument made fast, its bytes unchanged](spec/2026-12-21-spec-PLAY-dClosedLoop-40.md) | — | 1 | CLOSED | rev-1 | 2026-12-21 |
| [PLAY-dClosedLoop-41 — carries.py reads spec revisions only where used, in one batch](spec/2026-12-21-spec-PLAY-dClosedLoop-41.md) | — | 1 | CLOSED | rev-2 | 2026-12-21 |
| [TOOL-dClosedLoop-1 — the chain-packet door's carries pin moves to the batched carries blob](spec/2026-12-21-spec-TOOL-dClosedLoop-1.md) | — | 1 | CLOSED | rev-1 | 2026-12-21 |
<!-- /gen:build-units -->

Records: 631 bound to this build, across 4 record folder(s).

Ids no record names: none — every unit id is named by a record.

Ids no `spec-audit` record has ever named: PLAY-dClosedLoop-40 PLAY-dClosedLoop-41 TOOL-dClosedLoop-1.

Ids whose spec moved past its audited revision: none — 0 of 4 unit id(s) carry a pin.
<!-- /gen:build-index -->

<!-- gen:build-order -->

*No spec under this build declares an `order` verb; the build order is whatever its authored plan states.*
<!-- /gen:build-order -->

<!-- gen:build-edges -->

- **Child builds:** [dTrueNorth](../dTrueNorth/README.md)
<!-- /gen:build-edges -->

<!-- gen:build-routes -->

| Purpose | Read |
|---|---|
| the units | the units table above |
| briefs | `2026-12-21-prompt-TOOL-dClosedLoop-1-6-builder.md`, `2026-12-21-prompt-TOOL-dClosedLoop-1-5-prompt-writer.md` and 191 more under prompts/ |
| reviews | `2026-10-20-review-PLAY-dClosedLoop-1-whole-walk-c.md` (BLOCKED), `2026-10-20-review-PLAY-dClosedLoop-1-whole-walk-b.md` (BLOCKED) and 57 more under reviews/ |
| deviation | `2026-12-21-build-TOOL-dClosedLoop-1-deviation-1.md` |
| override | `2026-12-04-build-PLAY-dClosedLoop-1-override-3.md`, `2026-12-04-build-PLAY-dClosedLoop-1-override-2.md` and 1 more under build/ |
| red-fix | `2026-12-21-build-PLAY-dClosedLoop-40-red-fix-1.md` |
| widen | `2026-12-22-build-TOOL-dClosedLoop-1-widen-2.md`, `2026-12-21-build-PLAY-dClosedLoop-40-widen-1.md` |
| research | `2026-12-23-build-PLAY-dClosedLoop-1-instrument-pins.md`, `2026-12-04-build-PLAY-dClosedLoop-1-askfold.md` and 369 more under build/ |
| logs | `2026-10-21-build-PLAY-dClosedLoop-1-agent-ledger.md` |
| open asks | `BACKLOG.md`, 28 open |
| card ref | `refs/gov/builds/dClosedLoop/card` |
<!-- /gen:build-routes -->
