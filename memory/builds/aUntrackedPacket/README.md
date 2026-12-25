---
slug: aUntrackedPacket
opened: 2026-12-23
ids: TOOL-aUntrackedPacket-1
---

# aUntrackedPacket — the chain packet is generated and never committed, and a re-pin needs no owner

## The problem this build exists to solve

Every chain build commits a generated packet, and every change that moves it owes another commit. Moving an
instrument pin inside a live chain run also waits for a person to type `yes` at a console. TOOL-aCountedHours-18 holds
the owner's ruling of 2026-12-22: the packet stays generated and is no longer committed, and the departures report and
the re-pin stay but never wait for the owner or need a command the owner types.

## Expected improvements

- No commit of a build holds the packet, and every reader of it renders its own copy.
- An agent completes a harmless re-pin inside a live chain run, and a re-pin that changes content is caught and recorded.

## Detriments if this is not built

- A chain run stops at the next instrument change until the owner is at a console, as it did for about 7.4 hours.

## Build-level rules

- The owner's go is the group order of 2026-12-23, "Start all fixes that can run in parallel, dont wait".
- No spec audit is declared: the owner chose to go straight to code for this family of fixes.
- One closing diff review through the role agents, with at most 5 verifiers, then one full bar at the end.
- Nothing here merges into main or pushes. The owner decides the landing.
- No real re-pin is run and no console prompt is answered for the owner. Every live-run observation is made in a scratch clone.

## Parked decisions

none

<!-- roster:units -->
<!-- /roster:units -->

<!-- gen:build-index -->
**Build status:** INPROGRESS · 1 unit(s) · node a · opened 2026-12-23 · streams tooling
ids TOOL-aUntrackedPacket-1

<!-- gen:build-units -->
| Unit | Order | Tier | Status | Rev | Last change |
|---|---|---|---|---|---|
| [TOOL-aUntrackedPacket-1 — the chain packet is rendered where it is read, and a re-pin is judged by its output](spec/2026-12-23-spec-TOOL-aUntrackedPacket-1.md) | 1 | 2 | INPROGRESS | rev-3 | 2026-12-25 |
<!-- /gen:build-units -->

Records: 38 bound to this build, across 4 record folder(s).

Ids no record names: none — every unit id is named by a record.

Ids no `spec-audit` record has ever named: TOOL-aUntrackedPacket-1.

Ids whose spec moved past its audited revision: none — 0 of 1 unit id(s) carry a pin.
<!-- /gen:build-index -->

<!-- gen:build-order -->

| Step | Units | Parallel |
|---|---|---|
| 1 | `TOOL-aUntrackedPacket-1` | no |

A step's `Parallel` yes means its units share an order; `doc.build-method#m6-passes-commits-parallelism` still sequences two of them whose write sets intersect at dispatch.
<!-- /gen:build-order -->

<!-- gen:build-edges -->

*This build declares no parent and no build declares it as one.*
<!-- /gen:build-edges -->

<!-- gen:build-routes -->

| Purpose | Read |
|---|---|
| the units | the units table above |
| briefs | `2026-12-24-prompt-TOOL-aUntrackedPacket-1-fold-2.md`, `2026-12-24-prompt-TOOL-aUntrackedPacket-1-fix-brief-2.md` and 18 more under prompts/ |
| reviews | `2026-12-24-review-TOOL-aUntrackedPacket-1-diff-review-round3.md` (CLEAN WITH FIXES), `2026-12-24-review-TOOL-aUntrackedPacket-1-diff-review-round2.md` (CLEAN WITH FIXES) and 1 more under reviews/ |
| deviation | `2026-12-25-build-TOOL-aUntrackedPacket-1-deviation-8.md`, `2026-12-25-build-TOOL-aUntrackedPacket-1-deviation-7.md` and 6 more under build/ |
| widen | `2026-12-25-build-TOOL-aUntrackedPacket-1-widen-4.md`, `2026-12-25-build-TOOL-aUntrackedPacket-1-widen-3.md` and 2 more under build/ |
| research | `2026-12-23-build-TOOL-aUntrackedPacket-1-research-repin-check.md` |
| logs | `2026-12-23-build-TOOL-aUntrackedPacket-1-agent-ledger.md`, `2026-12-23-build-TOOL-aUntrackedPacket-1-1-acceptance-ledger.md` |
| card ref | `refs/gov/builds/aUntrackedPacket/card` |
<!-- /gen:build-routes -->
