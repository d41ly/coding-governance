---
slug: aRoomierLatch
opened: 2026-12-27
ids: TOOL-aRoomierLatch-1
status: OPEN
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
**Build status:** OPEN · 0 unit(s) · node a · opened 2026-12-27 · streams tooling
ids TOOL-aRoomierLatch-1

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
| briefs | `2026-12-27-prompt-TOOL-aRoomierLatch-1-brief.md` |
| card ref | `refs/gov/builds/aRoomierLatch/card` |
<!-- /gen:build-routes -->
