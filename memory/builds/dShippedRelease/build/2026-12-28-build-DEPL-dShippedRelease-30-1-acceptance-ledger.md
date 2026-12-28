# DEPL-dShippedRelease-30 — acceptance ledger

**Serves:** log DEPL-dShippedRelease-30
**Caused-by:** DEPL-dShippedRelease-30

The builder pass of 2026-12-28, node d. It ran no merge bar, no self-test, no suite and no gate leg but the naming lexicon. Each
criterion was seen by one case run alone, over a bare remote and its clones, `RUN_CLAIMS` on, every draw a process of its own.

**Evidences:** DEPL-dShippedRelease-30
- AC1 — `python deploy_fixture.py --case patch-chain` — `resolve_budget_root` answers the root for the root, its patch and the patch
  of that patch. Each draw is a `draw` key on the root's lease, `budget.py state --build` of the root prints `open` with both counted,
  and that of the build between prints `unfrozen` with none.
- AC2 — `--case concurrent-draws` — the first drawer is held between its lease and its draw until the second, in the other clone, lost
  that lease twice. The first prints `drawn` and the second `exhausted`, the chain holds one `draw` key, and the ref reads `landed`.
- AC3 — `--case old-tombstone` — another name of `concurrent-draws`, `leases.queued-claim-days` planted at `0`, the clones the other way
  round. Both print `drawn`. A second race is let run as it falls: the loser reads `epoch-fence · … lost the race`, then the first one's
  hold, then draws. `--lease prune` prints `prune refused — tombstone` for that lease, and a sweep of every lease leaves it.
- AC4 — `--case keep-waiting-third` — the runtime kit's own sweep raises the item three times over a ceiling that has passed. Two answers
  declare the wait again, the third prints `released — <sha8> · parked` and leaves the chain on `answer: parked`, both waits closed. No
  fourth item opens. `hold-close` with no terminal exits 2 and writes nothing.
- AC5 — `--case double-filing` — one red is filed in the landing's clone, in a second and, under `--origin cadence`, in a third. One claim
  stands at `derive_patch_slug`'s slug, which `check_claim_slug` admits. A second session, the second clone and the cadence each print
  `patch — already filed` with exit 0, at the lost claim and at the check of the placement. The remote holds no request record, so no
  `route-back` row, and the root's chain holds the one `patch:<slug>` draw.
- AC6 — `--case root-live` — another name of `patch-chain`. A root whose lease is live prints `contention` with exit 4 and its tip
  stands, held by another session and by the drawing one alike; so does a paused one and one released between two runs. After
  `--deploy unlease` the same draw prints `drawn`.
- AC7 — `--case pre-lease-root` — the same world. A closed build with no lease ref is drawn on, from a clone behind the default branch, and
  reads `status: landed` at epoch 1 with one `draw` key. `--case no-root` exits 2 naming `no-root`, and no lease is made.
- AC8 — `--case release-retry` — `run_release_promote` over an engine that never answers. Its retry writes one `release-retry` draw, and
  each `retry` the owner orders after that reads `exhausted`, asks the engine for nothing and raises an item. `--cause no-such` is refused,
  naming the closed set.
- AC9 — `--case draw-epoch` — the world of `patch-chain`. One draw by `budget.py draw` and one by the driver's `run_budget_draw` each raise
  the `epoch` by one over one `held` record, and the record with the `draw` key is the one that reads `landed`.

A root that a landing had handed over before it closed was drawn on twice in `patch-chain`: `read_handovers` still names that landing at its
epoch, and `read_lease_epoch` answers the epoch the last draw left.

A drawer killed between its lease and its draw was driven twice in `concurrent-draws`. Its hold is `contention` for another session, nothing
written, until that session's clone reads it stale, and then the next draw ends it. The killed session's own next draw goes on under the hold
at once. Each time the row that lands is the later draw's alone.

Two cases of `release_fixture.py`, `no-cas` and `promote-restart-fails`, hold over the changed retry, and `release-answers` over the changed
hold. The plants `patch-concurrent` and `patch-claims-unread` of `budget.py` hold as this unit states them, both patches drawing in turn.

The driver's suite was not run. Its new rows were read by scratch probes over a fixture repository, and each answered what its row asserts:
the refusals of `--for draw` and `--after`, the draw relayed at each exit, and the three answers to a lost create.
