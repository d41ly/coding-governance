# Stage 1 report: what is left to build of the six items

**Serves:** research TOOL-aBusyIdler-1 TOOL-aBusyIdler-2 TOOL-aBusyIdler-3 TOOL-aBusyIdler-4 TOOL-aBusyIdler-5 TOOL-aBusyIdler-6
**Caused-by:** TOOL-aBusyIdler-1

kind: research-return

Everything here was measured on node a on 23 and 24 December 2026. Local main is read at `c98353bda3`.

## The answer

Two units are worth building: the triage rule of unit 1, and the small date lookup of unit 4. Most of the
rest is already built on local main or on another session's branch. The timed run, `dFurnishedOrders`,
forked at `5a2644f0e3`, before any of those repairs, so it pays for waits that are already fixed.

## Ranking

| Rank | Unit | Before | Expected saving per unit | State | Pick |
|---|---|---|---|---|---|
| 1 | TOOL-aBusyIdler-1, triage and a close without a builder | unit 53 paid 16.1 min of driver calls and unit 57 paid 8.0 (PINNED 2026-12-24) | 4 to 20 min for each unit with nothing left (PINNED 2026-12-23); 0 for the others | specced, no open question | build |
| 2 | TOOL-aBusyIdler-3, the wake renews its claim | 47 of 52 resumes after a wake came from the claim (PINNED 2026-12-24) | about 1.7 min (PINNED 2026-12-23) | built by TOOL-aPunctualDriver-1, not landed | retired |
| 3 | TOOL-aBusyIdler-4, a cheaper date lookup in `--dispatch` | median 2.1 s for a live record, 7.4 s for an archive (PINNED 2026-12-24) | 0.1 to 0.4 min under load (PINNED 2026-12-23) | specced, one question | build, small |
| 4 | TOOL-aBusyIdler-2, the policy reader asks once | 13 child starts for one `Agent` call (PINNED 2026-12-24) | 0.16 min in all, 0.1 min for what is left (PINNED 2026-12-24) | larger half built by TOOL-aSharedAnswer-1, not landed | last, after it lands |
| none | TOOL-aBusyIdler-5, sibling merges under one hook run | median about 207 s of renders and hooks for a merge (PINNED 2026-12-23) | 0.5 to 1.5 min | the siblings conflict, and one merge would land without its hooks | do not build |
| none | TOOL-aBusyIdler-6, a queue by processor load | see below | none shown | one bar at a time per machine already exists | do not build |

Two of the five units of the request's sample had nothing left, 53 and 57. Units 54 and 56 needed a small
spec edit first, which differs from the request.

## What changed the figures

- **The dispatch median is mostly load.** The timed run's median was 49.9 s on 22 December and 92.2 s on the
  23rd, and 475.2 s in the request's window of three calls (PINNED 2026-12-24).
- **TOOL-aCountedHours-36 already repaired the dispatch on local main.** Its replay fell from about 300 s to (PINNED 2026-12-24)
  45 s late in a build (PINNED 2026-12-22).
- **TOOL-aKindredCheckout-1 already repaired the main cause of the guard's timeouts.** Overruns went from 106
  of 332 `Agent` calls to 1 of 26 (PINNED 2026-12-23), a small sample under another load.
- **Overruns still happen.** In this session the guard refused 2 of the first 15 launches under full load, and
  scratch-guard refused one Read. Unit 2 gives a plain Read nothing. The follow-up that would is a landed
  read without bash, candidate 3 of its research.

## The load on the machine

A sample of 41 s at about 00:07 on 24 December (PINNED 2026-12-24):

- Processor at 100%, 78% of it kernel time, with 78 threads queued on 16 logical processors.
- 1,135 new processes, 507 of them `bash.exe` and 150 `git.exe`. Shorter-lived ones were missed.
- They came from about ten worktrees. `dFurnishedOrders` had 10 of those that could be traced; 285 could not.
- `bash.exe` used 65.6 of 160 processor-seconds in ten seconds (PINNED 2026-12-24). The busiest were
  `check-memory-hygiene.sh`, as each commit and each quick check runs it. None was a stuck process.

So the load is the ordinary commits and checks of many sessions, which no gate queue holds. Fewer sessions
at once, or a cheaper hygiene check, would lower it. It is one sample, so it is a lead and not a finding.

## Built elsewhere and not landed

Read on the branches on 24 December. None is on main.

| Build | Branch | What it takes from this list |
|---|---|---|
| aPunctualDriver | `branch/fix-driver-ceaa6d` | item 3, and the card written by the dispatch |
| aSharedAnswer | `branch/gallant-panini-883ffb` | the repeated landed read of item 2 |
| aUntrackedPacket | `branch/fix-packet-bd1303` | the packet render, the largest cost inside the dispatch's spec checker |
| aLighterUnit | `branch/fix-method-cf69d4` | specs written later, so fewer go stale; it edits both files unit 1 edits |
| aSingleRefusal | `branch/fix-commits-78021e` | one refusal per commit, which lowers the cost of commits |

Unit 1 therefore builds after `dFurnishedOrders` and after aLighterUnit. Unit 4 builds after
`dFurnishedOrders`.

## Questions for the owner

1. Which units to build. The proposal is 1 and 4, with 2 left until TOOL-aSharedAnswer-1 has landed.
2. For unit 4, where the walk starts. The proposal is every commit that adds the path, option (b) of its
   spec: it keeps today's answer in every history tried, at the same cost.
3. Whether to declare a spec audit. The proposal is no: one text rule and one function do not need it.

## Limits

- No product code was written, and no bar and no slow suite was run.
- Every after figure is an estimate or a draft's measurement until a unit is built.
- The profile of the dispatch's spec checker comes from two runs of a gate that the researcher's role may not
  run. It ran them through a wrapper in a scratch clone, then reported it. Nothing in the repository changed.
- The researchers read main and the timed run's branch, not the other sessions' branches. That is why units 2
  and 3 were specced before their overlap was found.
