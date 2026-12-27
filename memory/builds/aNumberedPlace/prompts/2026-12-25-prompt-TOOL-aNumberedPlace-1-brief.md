# Brief — aNumberedPlace: waiting landings keep their order

**Serves:** research TOOL-aNumberedPlace-1
**Caused-by:** TOOL-aNumberedPlace-1

## The prompt

> Make waiting landings get the landing ticket in the order they started waiting, so one lander cannot be overtaken again and again.

— the task message of the session that started this one, 2026-12-25

> Build it now

— the owner, 2026-12-25, after reading why the order was left out, the evidence and the design below

## The brief

### Goal

A landing that waits for the landing ticket gets it before any landing that started to wait later. Take the smallest change
to `tools/push-main.sh` that prevents overtaking.

### Items

1. **TOOL-aNumberedPlace-1** — a waiting landing takes a numbered place on the remote, and only the lowest live number may
   take a ticket that is free.

The design the owner approved:

- **The place.** One ref a waiter, `refs/gov/landing-place/<branch>/<n>`, created by compare-and-swap with an empty lease.
  `n` is one more than the highest number listed. A creation that loses reads again and takes the next number. The number
  is the order, so no two machines compare clocks to decide who came first. The commit names the holder as the ticket does,
  and an expiry.
- **Who takes one.** Only a landing that has to wait. A landing that finds the ticket free and no live place of another
  holder takes the ticket at once and writes no place, so a landing with no rival costs no extra write.
- **Who may take the ticket.** A landing that finds the ticket free takes it only where no live place of another holder has
  a lower number than its own. With no place of its own, any live place of another holder is ahead of it. The compare-and-swap
  on the ticket still decides a race.
- **A renewal** of a ticket that is live and this holder's reads no place. A holder whose ticket has expired takes it anew,
  so it waits its turn.
- **A dead waiter.** A place lives about 15 minutes and its waiter renews it well before that. An expired place counts for
  nobody. The rule for a wrong clock is the ticket's: an expiry further ahead than one life plus 300 s reads as expired. PINNED: TOOL-aQueuedLanding-1 F2.
- **Exit 6.** The place stays, renewed just before the exit, so the same command run again within its life finds the place of
  its own holder and keeps the number. The exit-6 line says so.
- **After the take** the landing removes its own place. Expired places are removed by somebody, so the refs do not pile up.
- **A lander from before this unit** reads no place and can still overtake until its checkout has the new version. Nothing
  here can stop it, and the help page says so.
- **What the wait line says.** Where the ticket is free and an earlier waiter is ahead, the line names that waiter.

### Acceptance

- Two landings wait for a third one's ticket. The one that started later polls first after the drop, and the one that started
  first still gets the ticket. This test fails on the lander as it is at 465b13c464, where the later one gets it.
- A landing that arrives while the ticket is free and an earlier waiter is alive waits behind it.
- A waiter that died is passed once its place expires, with no command from anybody.
- A landing that ended with exit 6 and is run again keeps its number, and gets the ticket before a landing that began to
  wait after it.
- A landing with no rival writes no place.
- With `RUN_CLAIMS` not `on` nothing changes, and a remote that refuses the place's ref costs one line and no landing.
- `help/landing.md` states the order, the place's life and what an older lander does, and no longer says there is no order.

### Gates

The legs over the files the unit touches after the pass, and the closing review. The full bar runs at the push boundary.

### Non-goals

- `landing.order` and the queue of verified builds of `DEPL-dShippedRelease-12`. This orders waits, not builds, and leaves
  `refs/gov/landing-queue/` free for that unit.
- No change to how long a ticket lives, who may renew it, or a build keeping it after a failed landing.
- No new conf key, no new kit file, no new verb.
- No edit to `memory/builds/aQueuedLanding/` or `memory/builds/dShippedRelease/`.
- No edit to `.githooks/pre-push` or `tools/unattended/unattended.sh`.

### Limitations

- No agent of this build writes to this repository's origin, not even a test ref; the build lease that `/build` takes is the one exception. No ticket is released and no other worktree is touched.
- Suites run only on the owner's typed opt-in, so no builder runs one. A probe of the unit's own code in a scratch
  repository is allowed.
- A write to the remote runs the pre-push hook and costs about 3 to 8 s on node a, PINNED 2026-12-23 by
  `TOOL-aQueuedLanding-1`, so the renewals of a place stay few.
- `branch/vigilant-albattani-7f2607`, unmerged, changes the same three files in other places. Keep the change compact.
- A place names no machine and no path, as the ticket does not.
- One failed poll must not end a wait, and a state remembered from an earlier read is not used past its own expiry.
- The kits ship to repositories without a memory-tree kit or a driver. There the lander lands as it does today.

### Reuse

- `run_ticket_take`, `read_landing_ticket`, `write_landing_ticket` and `remove_landing_ticket` in `tools/push-main.sh`.
- `check_push_door` and `write_feed_success` in the same file, through which every coordination write goes.
- The arms of `tools/push-main.test.sh` from row 64 on, with their `write_ticket_plant` and scratch remote.
- `TOOL-aBoundedCeiling-12` is the same class one level down: a turnstile that reaps a dead holder and never a dead waiter.

Recall terms used: `landing ticket landing-queue push-main waiter fifo order turn compare-and-swap lease expiry clock skew landing.order overtake`

## Drawn from the session

> Points the design must settle: waiters are on different computers, so the order must live on the remote; a waiter that died must not block the others; a build that keeps its ticket after a failed landing, or renews it, while others wait; landers of an older version that know no order; what a lander that exits 6 and is run again keeps of its place. Take the smallest change that prevents overtaking.
— agent, the starting session's task message, 2026-12-25

> The code favours newcomers: a new waiter asks at once, then after 2, 4, 8 and 16 seconds. An old one asks every 30 seconds. [DERIVED: `run_ticket_take` at 465b13c464]
— agent, this session's report before the owner's answer, 2026-12-25

> `dSettledAccounts` took the ticket at 16:45:38 UTC. At 16:49 `origin/main` was still at 465b13c464.
— agent, the same report, read from the remote

## Owner confirmation

Asked: Should I add a waiting order to the lander now?
Answer: "Build it now"

Asked: Should its written design also get an independent audit before any code is written?
Answer: "No audit (Recommended)"
