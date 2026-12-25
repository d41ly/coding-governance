# Concept test: the watchers of one repository share one Git Bash scan

**Serves:** research TOOL-aLeashedReaper-3
**Caused-by:** TOOL-aLeashedReaper-3

kind: research-return

Every figure is PINNED 2026-12-23 on node a, a 16-core machine that other sessions kept busy. Every watcher and every process in
these tests was one the test started, in a scratch repository. The only processes ended were the test's own.

## What a tick costs

One read of a tick has three parts. The process table takes 0.03 s (PINNED 2026-12-23). The Windows half takes about 1 s, of which
0.2 s is processor time (PINNED 2026-12-23). The Git Bash walk of `/proc` takes 6 to 11 s in one shell (PINNED 2026-12-23). The walk is the cost, so the walk alone is shared. Each watcher still judges for itself.

## Before and after, 15 watchers

Each run lasted 80 s with a tick of 20 s (PINNED 2026-12-23).

| Run | Scans per tick | Cores | Watchers blind |
|---|---|---|---|
| before, machine at 100% | 10.7 | 3.75 | 0 of 15 (PINNED 2026-12-23) |
| first prototype, machine at 100% | 3.7 | 2.06 | 13 of 15 (PINNED 2026-12-23) |
| second prototype | 1.2 and 1.0 | 0.44 and 0.35 | 0 of 15 (PINNED 2026-12-23) |
| before, run between those two | 14.0 and 26.7 | 2.03 and 2.26 | 0 of 15 (PINNED 2026-12-23) |

The 26.7 counts the shells a hangup ended and the read resumed. (PINNED 2026-12-23) With one watcher nothing changes: 1.2 scans
before and 1.0 after. (PINNED 2026-12-23)

The first prototype failed. One scan passed its limit of 20 s (PINNED 2026-12-23), and each waiting watcher gave up after the same
time and scanned alone, all at once. Two changes answer it: a watcher waits one tick and a half, and a watcher that scanned alone
leaves its scan for the others too. A model of scans that often fail gives 2.2 per tick against 14.7 without sharing (PINNED 2026-12-23).

The second prototype did not share a scan that a hangup had cut and the reader had resumed. In a later run a hangup ended every first
shell, so nothing was shared and five watchers started 4.0 shells per tick (PINNED 2026-12-24). The third shares such a scan with
the count of its kept rows. It is the reading a watcher judges on today.

| Run on 2026-12-24, machine at 100% | Whole or cut scans per tick | Cores | Watchers blind |
|---|---|---|---|
| before, 5 watchers | 2.5 | 1.25 | 3 of 5 (PINNED 2026-12-24) |
| third prototype, 5 watchers | 0.7 | 0.32 | 0 of 5 (PINNED 2026-12-24) |
| before, 15 watchers | 6.5 | 2.68 | 15 of 15 (PINNED 2026-12-24) |
| third prototype, 15 watchers | 3.5 | 1.50 | 0 of 15 (PINNED 2026-12-24) |

In that last run a third of the scans passed their limit. With a lock that a process of the test never let go, 15 watchers went back to
8.0 shells per tick, and none was blind (PINNED 2026-12-24).

## What gets ended is unchanged

Five watchers in the mode that ends, with five owner processes of the test. One owner was ended. Before, its shell, that shell's
child and the `sleep` under them were ended after 53 s (PINNED 2026-12-23); after, the same three after 56 s (PINNED 2026-12-23). The four shells of living owners stayed.

## Each safety case, seen red

Each guard was broken alone in a copy, and the case named beside it failed.

| Guard | Case that failed without it |
|---|---|
| a scan is used once by one watcher | one scan twice |
| both clocks must show the grace | two scans under a grace apart, each clock alone |
| the scan is at most two ticks old | too old |
| a scan from the future is refused | from the future |
| the reader ran when the scan was taken | reader younger than the scan |
| the count of kept rows is written with the scan | a resumed scan is shared |
| the wait for the scanner ends | a hung scanner |
| the lock ends with its process | a dead scanner |
| the read before an end takes no shared scan | read again is its own |
| a row whose start the scan did not see is unread | a reused id |
| the file holds four keys | written, four keys only |

Also green, with no guard of their own to break: half a file, a text with no end line, and a scan that was refused, which leaves
no file. A second probe by the spec writer drove whole ticks and
found three more defects. The unit's spec names them in its section 4.

## What was not chosen

- One elected watcher scans and the others only read. It needs no lock, but when its scan fails every other watcher scans at once.
- A scanner process of its own. It is one more process to start, watch and end.
- The heartbeat files as the carrier. A heartbeat is per session and the hook reads it, so the scan's rows do not belong in it.
