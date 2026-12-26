# DEPL-dShippedRelease-93 — acceptance ledger

**Serves:** log DEPL-dShippedRelease-93
**Caused-by:** DEPL-dShippedRelease-93

The builder pass of 2026-12-26, node d. It ran no merge bar, no self-test and no gate leg but the naming lexicon. Each
line below was seen through `deploy_fixture.py --case <name>`, over a scratch remote and its clones, `RUN_CLAIMS` on.

**Evidences:** DEPL-dShippedRelease-93
- AC1 — `engine-land-direct` — the build queued first is landed by `push-main.sh --land --slug fixture`, with no `land`
  verb, one record committed on the prepared merge, so the tree that lands is none that was queued. The queue ends on an
  exit row reading `why: landed` and naming the landed tree, and the build behind, held before the landing, is admitted
  while the landed one's lease still reads `live`.
- AC2 — `engine-two-runs-queue` — a spec run lands and its build reads `held`, since it shipped no unit. The build behind is
  admitted after the landing, after the driver's `--lease release`, and after a second session's `--lease acquire`. The tree
  the build run then queues stands behind it and keeps its place.
- AC3 — `engine-queue-exit-fails` — with the verb stubbed to exit 1 the lander exits 0, prints
  `queue exit not written · stubbed to fail`, and its outcome record reads `landed-gated`. Run again with the verb back, it
  finds its commit held by the remote and writes the row.

With no loop kit beside the lander, `--plant no-turn-no-kit` still prints one `no landing turn` line and lands.

Each case reads MISSED with its mechanism cut out in a scratch copy of the tools. With the exit taken out of the EXIT trap,
AC1's row is missing and AC2's build behind waits both after the landing and once the build run holds the lease. With
the row read for its own tree alone, AC1's build behind waits. With a failed write exiting 1, AC3's exit is wrong.

**DEPL-dShippedRelease-151.** `deploy_items.py --fixture --plant class-attended-lost` takes the remote away inside the push.
Without the repair the attended landing's record read `refused` where `--land`'s read `unreachable`; with it both read
`unreachable`.

**The arm.** The `New arm:` line is written: the cases run in `deploy_fixture.py --all`, the `deploy items` leg, and two of
them in `push-main self-test`. Their RED and their green there are OWED to the close.
