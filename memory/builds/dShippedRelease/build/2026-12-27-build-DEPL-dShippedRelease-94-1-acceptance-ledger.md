# DEPL-dShippedRelease-94 — acceptance ledger

**Serves:** log DEPL-dShippedRelease-94
**Caused-by:** DEPL-dShippedRelease-94

The builder pass of 2026-12-27, node d. It ran no merge bar, no self-test and no gate leg but the naming lexicon. Every
criterion was seen by one case or one plant run by name, over a bare remote and its clones, `RUN_CLAIMS` on.

**Evidences:** DEPL-dShippedRelease-94
- AC1 — `python deploy_fixture.py --case engine-late-close-released` — another name of `engine-two-runs-queue`. After
  `deploy.unlease` handed the build lease over, a further landing that defers both units has its close held on
  `check_core_settled`. Once its verdict is in, `--deploy close` prints `push-main: fence — none · terminal build ·
  carry-forward`, the transition reaches the default branch as records alone, and it holds row T3. The lease still reads
  `released` at the commit it had, and the turn is given back.
- AC2 — `python deploy_items.py late-records --slug fixture` — asked in the same case under each row of the table. It exits 0 on
  a terminal lease, on a released one and on another run's after a landing that carries units forward, and 1 on this session's,
  on each lease not terminal of a landing that deferred nothing, on a fence read that is `offline` or exits 2, on a lease that
  reads `unknown` and with the remote gone. No lease on the remote exits 0 after a landing that carries.
- AC3 — `bash tools/push-main.sh --land --slug fixture --records-after-close` — run by the plant `records-after-close` with a
  product file in the range on a released lease. It exits 1, naming `records-landing`, and the remote's tip is the one it was
  before. In the same plant a lease handed over at the first ask and held by this session at the second is refused there, and
  so is an answer of `late-records` that the lander does not know.

A fence line is read by its exit and its whole text in `check_fence_causes`, a cause nobody knows and a warning beside the
line among its rows. `test_newest_carried` was read over two landings in both orders, the newer one deferring nothing.

The late close over a tombstone was seen again by `engine-late-close`, another name of `engine-records`, and the terms of the
close by `engine-late-close-held`, another name of `engine-close`. A first run of `engine-late-close-released` after an edit was
cut off by this pass's own bound and says nothing; the runs after it held.

No arm was seen red here. The staged breaks of section 7 are the main loop's at the close.
