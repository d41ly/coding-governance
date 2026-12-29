---
slug: aProppedDoor
slug-grammar: words=1-3 style=humorous date=none
opened: 2026-12-26
ids: TOOL-aProppedDoor-1 TOOL-aProppedDoor-2 TOOL-aProppedDoor-3 TOOL-aProppedDoor-4 TOOL-aProppedDoor-5 TOOL-aProppedDoor-6 TOOL-aProppedDoor-7 TOOL-aProppedDoor-8 TOOL-aProppedDoor-9 TOOL-aProppedDoor-10 TOOL-aProppedDoor-11 TOOL-aProppedDoor-12 TOOL-aProppedDoor-13 TOOL-aProppedDoor-14 TOOL-aProppedDoor-15 TOOL-aProppedDoor-16
authorized-by: prompt
---

# aProppedDoor — every build opens as a run, and attending one adds pause points to it

## The problem this build exists to solve

Agents open gov builds with no run record. The guard that refuses a turn end and the guard that refuses a question both
look for that record first, so with none they allow both, and the build waits for the owner. The diagnosis, the designs
tested and the plan this build carries out are the report of `aStandingOrder`, its section 5.

## Expected improvements

- Every build, however it was asked for, has a run record from its opening, so both guards hold it to going on.
- An owner who wants to attend gets a run with pause points. Under `confirm-steps` and `confirm-acts` it never lands unasked.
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
**Build status:** CLOSED · 8 unit(s) · node a · opened 2026-12-26 · streams tooling
ids TOOL-aProppedDoor-1 TOOL-aProppedDoor-2 TOOL-aProppedDoor-3 TOOL-aProppedDoor-4 TOOL-aProppedDoor-5 TOOL-aProppedDoor-6 TOOL-aProppedDoor-7 TOOL-aProppedDoor-8 TOOL-aProppedDoor-9 TOOL-aProppedDoor-10 TOOL-aProppedDoor-11 TOOL-aProppedDoor-12 TOOL-aProppedDoor-13 TOOL-aProppedDoor-14
ids TOOL-aProppedDoor-15 TOOL-aProppedDoor-16

<!-- gen:build-units -->
| Unit | Order | Tier | Status | Rev | Last change |
|---|---|---|---|---|---|
| [TOOL-aProppedDoor-1 — one definition of what opening a build may write, measured against the tip the remote advertises](spec/2026-12-26-spec-TOOL-aProppedDoor-1.md) | 1 | 2 | CLOSED | rev-2 | 2026-12-26 |
| [TOOL-aProppedDoor-6 — a transcript line that is only an app notice is no owner turn](spec/2026-12-26-spec-TOOL-aProppedDoor-6.md) | 1 | 1 | CLOSED | rev-2 | 2026-12-26 |
| [TOOL-aProppedDoor-7 — `run.py` says who drives, and names the session where no supervisor starts](spec/2026-12-26-spec-TOOL-aProppedDoor-7.md) | 1 | 1 | CLOSED | rev-3 | 2026-12-26 |
| [TOOL-aProppedDoor-2 — one command opens a build, and reopens one that has landed](spec/2026-12-26-spec-TOOL-aProppedDoor-2.md) | 2 | 2 | CLOSED | rev-4 | 2026-12-27 |
| [TOOL-aProppedDoor-3 — an owner who asks to attend gets a held run, and only the owner's record releases it](spec/2026-12-26-spec-TOOL-aProppedDoor-3.md) | 3 | 2 | CLOSED | rev-4 | 2026-12-27 |
| [TOOL-aProppedDoor-5 — a commit that does a build's work is refused while the build has no live run](spec/2026-12-26-spec-TOOL-aProppedDoor-5.md) | 3 | 2 | CLOSED | rev-4 | 2026-12-27 |
| [TOOL-aProppedDoor-4 — the kickoff opens the build as a run, and only words the owner typed make it attended](spec/2026-12-26-spec-TOOL-aProppedDoor-4.md) | 4 | 2 | CLOSED | rev-4 | 2026-12-27 |
| [TOOL-aProppedDoor-8 — the stop guard's refusals start again when the run makes a commit](spec/2026-12-26-spec-TOOL-aProppedDoor-8.md) | 5 | 1 | CLOSED | rev-2 | 2026-12-26 |
<!-- /gen:build-units -->

Records: 134 bound to this build, across 4 record folder(s).

Ids no record names: none — every unit id is named by a record.

Ids no `spec-audit` record has ever named: TOOL-aProppedDoor-1 TOOL-aProppedDoor-2 TOOL-aProppedDoor-3 TOOL-aProppedDoor-4 TOOL-aProppedDoor-5 TOOL-aProppedDoor-6 TOOL-aProppedDoor-7 TOOL-aProppedDoor-8.

Ids whose spec moved past its audited revision: none — 0 of 8 unit id(s) carry a pin.
<!-- /gen:build-index -->

<!-- gen:build-order -->

| Step | Units | Parallel |
|---|---|---|
| 1 | `TOOL-aProppedDoor-1`, `TOOL-aProppedDoor-6`, `TOOL-aProppedDoor-7` | no |
| 2 | `TOOL-aProppedDoor-2` | no |
| 3 | `TOOL-aProppedDoor-3`, `TOOL-aProppedDoor-5` | no |
| 4 | `TOOL-aProppedDoor-4` | no |
| 5 | `TOOL-aProppedDoor-8` | no |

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
| briefs | `2026-12-27-prompt-TOOL-aProppedDoor-4-fix-guide.md`, `2026-12-27-prompt-TOOL-aProppedDoor-1-2-spec-writer.md` and 36 more under prompts/ |
| reviews | `2026-12-26-review-TOOL-aProppedDoor-1-diff-review-round3.md`, `2026-12-26-review-TOOL-aProppedDoor-1-diff-review-round2.md` and 1 more under reviews/ |
| deviation | `2026-12-27-build-TOOL-aProppedDoor-4-deviation-43.md`, `2026-12-27-build-TOOL-aProppedDoor-4-deviation-42.md` and 44 more under build/ |
| change | `2026-12-29-build-TOOL-aProppedDoor-4-change-1.md` |
| red-fix | `2026-12-27-build-TOOL-aProppedDoor-3-red-fix-8.md`, `2026-12-27-build-TOOL-aProppedDoor-3-red-fix-7.md` and 6 more under build/ |
| widen | `2026-12-26-build-TOOL-aProppedDoor-8-widen-7.md`, `2026-12-26-build-TOOL-aProppedDoor-5-widen-5.md` and 8 more under build/ |
| leg-tail | `2026-12-27-build-TOOL-aProppedDoor-1-leg-tail-9.md`, `2026-12-27-build-TOOL-aProppedDoor-1-leg-tail-8.md` and 7 more under build/ |
| flake | `2026-12-27-build-TOOL-aProppedDoor-1-flake-5.md`, `2026-12-27-build-TOOL-aProppedDoor-1-flake-4.md` and 3 more under build/ |
| logs | `2026-12-27-build-TOOL-aProppedDoor-4-4-stop-copy-script.txt`, `2026-12-27-build-TOOL-aProppedDoor-4-3-acceptance-script.txt` and 12 more under build/ |
| open asks | `BACKLOG.md`, 6 open |
| card ref | `refs/gov/builds/aProppedDoor/card` |
<!-- /gen:build-routes -->
