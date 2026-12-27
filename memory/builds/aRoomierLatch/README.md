---
slug: aRoomierLatch
opened: 2026-12-27
ids: TOOL-aRoomierLatch-1
---

# aRoomierLatch — two record hooks get the time a loaded machine needs

## The problem this build exists to solve

The `intake` hook saves each owner prompt and has 5 s to do it. On a loaded machine it runs past that, and under
`runtime.hook-failure` `closed` a pack that overruns is a refusal, so the owner's prompt is thrown away. `annotations-read`
overruns its 10 s after ordinary tool calls the same way. Both were seen on 2026-12-27 in the SDR repository on node a.

## Expected improvements

- An owner's prompt is not refused because the machine is busy.
- A finished tool call is not reported as blocked for the same reason.

## Detriments if this is not built

- The owner types the same prompt again and again whenever other runs load the machine.

## Build-level rules

- No spec audit is declared for this build.
- The meaning of `runtime.hook-failure` does not move: a hook that truly fails still refuses.
- `C:/projects/sdr` is never written. The merge into main and the push wait for the owner.
- No slow suite runs without the owner's typed opt-in.

## Parked decisions

none

<!-- roster:units -->
<!-- /roster:units -->

<!-- gen:build-index -->
**Build status:** CLOSED · 1 unit(s) · node a · opened 2026-12-27 · streams tooling
ids TOOL-aRoomierLatch-1

<!-- gen:build-units -->
| Unit | Order | Tier | Status | Rev | Last change |
|---|---|---|---|---|---|
| [TOOL-aRoomierLatch-1 — the `intake` and `annotations-read` packs get a budget of 30000 ms](spec/2026-12-27-spec-TOOL-aRoomierLatch-1.md) | 1 | 1 | CLOSED | rev-1 | 2026-12-27 |
<!-- /gen:build-units -->

Records: 6 bound to this build, across 3 record folder(s).

Ids no record names: none — every unit id is named by a record.

Ids no `spec-audit` record has ever named: TOOL-aRoomierLatch-1.

Ids whose spec moved past its audited revision: none — 0 of 1 unit id(s) carry a pin.
<!-- /gen:build-index -->

<!-- gen:build-order -->

| Step | Units | Parallel |
|---|---|---|
| 1 | `TOOL-aRoomierLatch-1` | no |

A step's `Parallel` yes means its units share an order; `doc.build-method#m6-passes-commits-parallelism` still sequences two of them whose write sets intersect at dispatch.
<!-- /gen:build-order -->

<!-- gen:build-edges -->

*This build declares no parent and no build declares it as one.*
<!-- /gen:build-edges -->

<!-- gen:build-routes -->

| Purpose | Read |
|---|---|
| the units | the units table above |
| briefs | `2026-12-27-prompt-TOOL-aRoomierLatch-1-brief.md`, `2026-12-27-prompt-TOOL-aRoomierLatch-1-4-builder.md` and 3 more under prompts/ |
| logs | `2026-12-27-build-TOOL-aRoomierLatch-1-1-acceptance-ledger.md` |
| card ref | `refs/gov/builds/aRoomierLatch/card` |
<!-- /gen:build-routes -->
