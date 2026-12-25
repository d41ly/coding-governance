# Brief — aQueuedLanding: landings take turns, and an override files what it owes

**Serves:** research TOOL-aQueuedLanding-1 TOOL-aQueuedLanding-2 TOOL-aQueuedLanding-3
**Caused-by:** TOOL-aCountedHours-14

## The prompt

> Start all fixes that can run in parallel, dont wait

— the owner, 2026-12-22, relayed by the session that opened the review aCountedHours, which handed this session the ask
`TOOL-aCountedHours-14`.

## The brief

### Goal

One build at a time holds the right to land, from its prepared merge to its push, so no other landing voids that merge. A build that
lands on an owner override leaves the list of reds it owes in its own folder.

### Items

1. **TOOL-aQueuedLanding-1** — the landing ticket, in `tools/push-main.sh`.
2. **TOOL-aQueuedLanding-2** — the owed reds, filed with the override against the build that skipped the bar.
3. **TOOL-aQueuedLanding-3** — `push-main.sh --carry` calls a build's own merge commit FOREIGN when its subject does not name the
   build, as `0ca044ccbe` does not. It must never start to admit another build's commit.

### Acceptance

- Two builds that prepare together land one after the other with no prepared merge voided, in a scratch repository with a scratch remote.
- A ticket whose holder died expires by itself.
- A push that ignores the ticket is refused or at least named.
- An override files its owed reds where the skipping build owns them.
- Both landing paths take the ticket: the in-place one a run uses, and the attended one from the main checkout.

### Gates

The legs over the files each unit touches after each unit, and the full bar once at the end.

### Non-goals

- The landing queue and `landing.order` of `DEPL-dShippedRelease-12`, which orders verified builds. This build adds a turn, not an order.
- No change to what a bar grades, and no change to how a red is attributed.

### Limitations

- `.githooks/pre-push` and `tools/unattended/unattended.sh` belong to sibling sessions. A line needed there stays small and is reported.
- No push to this repository's origin, not even of a test ref, and no write in the main checkout.
- Suites run only on the owner's typed opt-in, so no builder runs one.
- The kits ship to repositories that hold no lease and no driver. There the lander lands as it does today and says so.

### Reuse

- The cadence lease `--lease acquire|renew|release|status run <cadence> <period>` of `tools/unattended/unattended.sh`, which
  `DEPL-dShippedRelease-12` names as the seam for a landing turn.
- `gov_record.py new ask` and `build_records.py new override` of the memory-tree kit.
- `resolve_commit_build` and `check_carry_set` in `tools/push-main.sh`.

## Drawn from the session

> Done when: two builds that prepare together land one after the other with no prepared merge voided, in a scratch repository with a scratch remote. A ticket whose holder died must expire by itself, so no landing waits forever. A push that ignores the ticket is refused or at least named. An override files its owed reds where the skipping build owns them.
— agent, the starting session's task message

## Owner confirmation

Asked: which fixes of the review to start
Answer: "Start all fixes that can run in parallel, dont wait"
