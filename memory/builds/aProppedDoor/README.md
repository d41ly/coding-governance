---
slug: aProppedDoor
slug-grammar: words=1-3 style=humorous date=none
opened: 2026-12-26
ids: TOOL-aProppedDoor-1 TOOL-aProppedDoor-2 TOOL-aProppedDoor-3 TOOL-aProppedDoor-4 TOOL-aProppedDoor-5 TOOL-aProppedDoor-6 TOOL-aProppedDoor-7 TOOL-aProppedDoor-8
authorized-by: prompt
status: OPEN
---

# aProppedDoor — every build opens as a run, and attending one adds pause points to it

## The problem this build exists to solve

Agents open gov builds with no run record. The guard that refuses a turn end and the guard that refuses a question both
look for that record first, so with none they allow both, and the build waits for the owner. The diagnosis, the designs
tested and the plan this build carries out are the report of `aStandingOrder`, its section 5.

## Expected improvements

- Every build, however it was asked for, has a run record from its opening, so both guards hold it to going on.
- An owner who wants to attend gets a run with pause points, which never lands unasked.
- Work outside a run is refused at the commit and again at the push.

## Detriments if this is not built

- 42 of the 104 stops recorded on node a keep coming back, one session at a time.
- A brief that says "attended" keeps deciding a posture the policy already decided.

## Build-level rules

- One rule carries it: every build opens as a run. The `attendance` values keep the meaning they landed with, and none of them
  means "no run".
- The refusal of work outside a run starts at a cutoff date, so builds already open keep their posture.
- No landing gate is built: `--close` already waits for the owner under `confirm-steps` and `confirm-acts`.
- Each unit's red case, named in the report's table, is seen red before the unit closes.
- The supervisor's repair and the retirement of the two Skills are later builds.

## Parked decisions

none

<!-- roster:units -->

| # | Unit | Mechanism |
|---|---|---|
| 1 | `TOOL-aProppedDoor-1` | one definition of what opening a build may write: the new build folder, and outside it only the bytes the renderers give for the default branch plus this build's row; carried commits measured against the tip the remote advertises |
| 2 | `TOOL-aProppedDoor-2` | one command that opens a build, and reopens one that has landed, whatever `attendance` reads: it renders, commits the folder and preflights. Needs `TOOL-aProppedDoor-1` |
| 3 | `TOOL-aProppedDoor-3` | a build the owner asks in chat to attend opens held, and only the owner's own record releases the hold or an attended pause. Needs `TOOL-aProppedDoor-2` |
| 4 | `TOOL-aProppedDoor-4` | the kickoff Skill and `/build` call that command, step 5 no longer stops for a go, and a brief's "attended" decides nothing. Needs `TOOL-aProppedDoor-2` and `TOOL-aProppedDoor-3` |
| 5 | `TOOL-aProppedDoor-5` | no work without a live run record: the commit hook refuses it and the push repeats the check, for builds opened from a cutoff date on. Needs `TOOL-aProppedDoor-1` and `TOOL-aProppedDoor-2` |
| 6 | `TOOL-aProppedDoor-6` | an app notice is no owner turn |
| 7 | `TOOL-aProppedDoor-7` | `run.py` says who drives: where no supervisor starts it names the session as the driver and mints no hosted act |
| 8 | `TOOL-aProppedDoor-8` | the stop guard's refusals renew when the run makes a commit, beside today's renewal in a new session |
<!-- /roster:units -->

<!-- gen:build-index -->
**Build status:** OPEN · 0 unit(s) · node a · opened 2026-12-26 · streams tooling
ids TOOL-aProppedDoor-1 TOOL-aProppedDoor-2 TOOL-aProppedDoor-3 TOOL-aProppedDoor-4 TOOL-aProppedDoor-5 TOOL-aProppedDoor-6 TOOL-aProppedDoor-7 TOOL-aProppedDoor-8

<!-- gen:build-units -->
*No spec under this build carries a status header; the status above is declared in the front matter.*
<!-- /gen:build-units -->

Records: 4 bound to this build, across 1 record folder(s).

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
| briefs | `2026-12-26-prompt-TOOL-aProppedDoor-1-spec-brief.md`, `2026-12-26-prompt-TOOL-aProppedDoor-1-brief.md` and 2 more under prompts/ |
| card ref | `refs/gov/builds/aProppedDoor/card` |
<!-- /gen:build-routes -->
