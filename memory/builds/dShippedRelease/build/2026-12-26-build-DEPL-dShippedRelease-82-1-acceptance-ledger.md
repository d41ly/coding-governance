# DEPL-dShippedRelease-82 — acceptance ledger

**Serves:** log DEPL-dShippedRelease-82
**Caused-by:** DEPL-dShippedRelease-82

The builder pass of 2026-12-26, node d. It ran no merge bar, no self-test and no gate leg but the naming lexicon. Each
line below was seen through `deploy_fixture.py --case <name>`, over a scratch remote and its clones, `RUN_CLAIMS` on.

**Evidences:** DEPL-dShippedRelease-82
- AC1 — `engine-spec-run-land` — with every unit row `DEFERRED` and its parent reading `held` to the end, `land` exits 0,
  `git ls-remote` prints the landed commit at the default branch, and the lander's own record reads `landed-gated`. Tried
  ahead of the flip, the same landing is queued `parents-admit: no`, the lander exits 5 and the branch does not move.
- AC2 — `engine-spec-run-land` — with one row still `OPEN` the `parents` verb exits 3 on `awaiting` and names the row to
  flip. A flip in the working tree alone changes nothing. Once it is committed the same verb exits 0.
- AC3 — `engine-spec-run-reentry` — the build queued ahead of its flip and again after it holds an entry reading `no`,
  then one reading `yes`. The later one is judged for both, `admit` exits 0, and the build queued between them waits.

Each case reads MISSED with its mechanism cut out in a scratch process. With `parents-admit` written `no` for every entry,
the landing after the flip is held at lander exit 5 and the second entry strands. With the exemption read as true whatever
the rows say, the walk ahead of the flip passes and the landing goes through.

**The arm.** The `New arm:` line is written: both cases run in `deploy_fixture.py --all`, the `deploy items` leg. Its RED
and its green there are OWED to the close.
