**Serves:** research TOOL-aQueuedLanding-1 TOOL-aQueuedLanding-2 TOOL-aQueuedLanding-3
**Caused-by:** TOOL-aQueuedLanding-1

# Concept test and design — a landing ticket, owed reds, and the carry false alarm

kind: research-return

Node `a`, 2026-12-23. Every probe ran in scratch repositories against a scratch bare remote on the same disk. The scripts are in the
sibling record `-1-concept-test-instruments.md`.

## 1. The ticket (unit 1)

### Rejected: the cadence lease

`unattended.sh --lease acquire run landing <branch>` is the seam `DEPL-dShippedRelease-12` names. It does not fit, by reading:

- Every lease kind shares one life, `leases.expiry-hours`, 24 h. A dead holder would block every landing for a day.
- `acquire` never takes another holder's expired lease.
- It needs a session id and a binding. The owner's terminal has neither, and the attended landing runs there.
- Offline it queues and exits 0, so a caller reads "taken" where nothing was taken.
- It lives in the driver, which another session is changing.

### Chosen: one compare-and-swap ref the lander writes itself

`refs/gov/landing/<branch>` holds an empty-tree commit whose message carries `holder`, `until` and `since`. It is taken, renewed and
dropped by `git push --force-with-lease=<ref>:<tip read>`, the primitive the leases already use.

**Corrected the same day.** The ref is `refs/gov/landing-ticket/<branch>`. `DEPL-dShippedRelease-1` and `TOOL-dCalibratedLens-2` spec
landing records at `refs/gov/landing/<sha>`, and would read a ticket named `main` as one of them.

### What the probe showed

| Case | Result |
|---|---|
| 20 rounds, three takers at once | exactly one winner in each of the 20 |
| Two builds prepare together, with the ticket | both landed on the first try; the second polled twice |
| The same with no ticket (control) | the second prepared merge was VOID |
| Life 40 s: a second taker at 4 s | refused (PINNED, 2026-12-23) |
| The same ticket after its life | taken at 44 s (PINNED, 2026-12-23) |
| The old holder renews after losing it | refused |

The first run of the expiry case used a life of 2 s (PINNED, 2026-12-23) and printed `BAD, taken live`.
Taking a ticket costs about 2 s on this machine (PINNED, 2026-12-23), so that ticket had expired before the second taker read it.
The rerun with a 40 s life (PINNED, 2026-12-23) is the row above.

**Not shown:** clocks that differ between two machines, a remote over a network, and a remote that refuses `refs/gov/`.

### Decisions

- **Switch.** The ticket is taken only where the repository already writes gov refs to its remote, `RUN_CLAIMS="on"`. Elsewhere the lander
  lands as it does today. No new key.
- **Holder.** `build:<slug>` where `--slug` is given, else the host and the absolute git dir.
- **Life.** 3 h, by an environment variable. Nine recent landings took from about 20 min to about 2 h 15 min from prepare to push. A time
  further ahead than one life reads as expired, so a wrong clock cannot hold the branch.
- **Who takes it.** `--prepare` before it reads the tip, kept on success and dropped where that call took it and then failed. `--land`
  renews or takes it, drops it once landed, and keeps it on a red. The attended path takes it before its fetch and drops it on EXIT.
  `--prepared` and `--carry` stay read-only.
- **Busy.** Wait with a poll that names the holder and the expiry, up to a bound, then stop with a code of its own. A bound of 0 stops at once.
- **Release.** One verb drops a named build's ticket: for an abandoned landing, and for the owner's urgent one.
- **A push that ignored it.** Where main moved while a holder's ticket was live, its `--land` names the commits that moved it. The
  pre-push hook already refuses a raw push, so only `--no-verify` or an older lander gets there.
- **A remote that will not take the ref.** Say so in one line and land as today. The fast-forward push stays the correctness check: the
  ticket saves work, it never decides whether a push is right.

Left out: an order among waiters, which is `DEPL-dShippedRelease-12`'s, and fencing the ticket inside the atomic push.

## 2. Owed reds (unit 2)

`build_records.py new override` is the one door both landing paths record an override through, so the filing goes there. For an override
of the bar it files one ask in the overriding build's own `BACKLOG.md` through `gov_record.py new ask`. The ask lists the legs whose
newest gate-ledger row is red, each with its sha, and says that the whole bar is owed where no bar judged HEAD. `read_ledger_row` already
reads the ledger's nine fields.

Rejected: filing from the lander at its exit 4, "landed ungated". The landing is over by then and the row would dirty the tree.

## 3. The carry false alarm (unit 3)

`0ca044ccbe` has first parent `daba964720`, a records commit of aCountedHours, and second parent `dcfa9270`, a tip of origin/main. Its
combined diff touches `memory/DECISIONS.md` and `memory/backlog/TOOL.md` only, so no folder and no claim names a build and the answer is
`unknown`.

The rule: only where the answer would be `unknown`, and only for a merge whose every parent after the first is an ancestor of the
advertised tip, the build is the first parent's, by the same function. Such a merge brings in nothing the remote does not hold already. A
merge of another build's unlanded branch keeps a parent outside the tip, so it stays FOREIGN.

**Corrected the same day.** The spec writer's probe showed that this rule admits a merge whose first parent has already landed, whoever
made it. The spec adds the condition that the first parent is outside the advertised tip.
