# What shows, from outside, that a run stopped on its login or its limit

**Serves:** research TOOL-aNarrowedTick-2
**Caused-by:** TOOL-aCountedHours-22

kind: research-return

Every count here is PINNED, measured on node a on 2026-12-23 by the researcher of this build. Times are UTC.

## The pick

The tail of the run session's own transcript. The run is stopped where the last main-chain `assistant` record carries
`isApiErrorMessage: true` and an `error` of the login or limit set. Only a later normal assistant record clears it.
User, queue and untimed records do not, because the idle wake keeps writing those while the login is expired.

| Candidate | Test it could lose | Result |
|---|---|---|
| The last `stall` line of the runtime journal | It holds a line for the outage, and stops naming it once the run recovers | Lost both. The journal holds no stall line, so it finds 0 of 4 stops, and a line has no recovered state. |
| The transcript's tail | It finds the outage, with no alarm on a run that went on by itself or had finished | Survived. 4 of 4 stops, 0 false alarms, worst delay 567 s (PINNED 2026-12-23) at a ten-minute tick. |
| `claude auth status`, the tick's login probe | It reads logged in while sessions work, and shows a limit | Lost both. It answered logged out while a session was being served, and no key of its answer is a limit. |

The replay covered the 8 bound sessions whose transcript is on this node. The other 81 sessions ever bound have none here.

## The four real stops

| Run | Error | Waited |
|---|---|---|
| dWellOiledMachine, 2026-12-19 02:33:32Z | `authentication_failed`, status 401 | 344 min, ended by a person |
| dWellOiledMachine, 2026-12-20 02:31:58Z | `rate_limit`, status 429, `quotaLimits` rejected | 31.6 min |
| dBoundRoles | `rate_limit` | 377 min, 39 errors in one episode |
| aTetheredBrood, while HELD for an owner decision | `rate_limit` | 664 min |

Over 5,024 transcripts the `error` values are `rate_limit` 83, every one with `quotaLimits` rejected, `authentication_failed` 5,
`server_error` 3 and `invalid_request` 2. The last two are neither a login nor a limit.

## What the build has to work with

- `--liveness` prints `transcript:`, `session:`, `phase:` and `verdict:`, and `read_liveness` in `tools/runtime/resume-tick.sh`
  already receives them. No new finder is needed.
- About 295 KB (PINNED 2026-12-23) separated an error from the next good reply in two sessions, so a 256 KiB tail can miss it.
- An owner item is addressed to `project`, and no card or hook shows that mailbox. No push channel is registered here.
  The session card does show the health events of the last 24 hours.
- The supervisor holds a headless act's launches on a limit and raises `hold-ceiling` after six hours by default.
- No scheduled task runs the node tick on this node, so nothing runs this report until one is registered.
