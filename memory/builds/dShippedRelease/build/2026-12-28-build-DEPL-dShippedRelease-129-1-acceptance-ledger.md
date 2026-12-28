# DEPL-dShippedRelease-129 — acceptance ledger

**Serves:** log DEPL-dShippedRelease-129
**Caused-by:** DEPL-dShippedRelease-129

The builder pass of 2026-12-28, node d. It ran no merge bar, no self-test, no suite and no gate leg but the naming lexicon. The
criteria were seen by one case run alone, over a bare remote and its clones, `RUN_CLAIMS` on.

**Evidences:** DEPL-dShippedRelease-129
- AC1 — `python deploy_fixture.py --case engine-handover-no-release` — another name of `engine-two-runs-late-close`. The spec run
  holds its lease at epoch 2 and no record of that lease is `released`. A raw write puts that epoch on its landing record, as
  `handover-epoch` and as `record-epoch`. The close exits 3 on `forged · handover-epoch`, since the lease's history hands that
  landing over at no epoch.
- AC2 — `unattended.sh --lease released build <slug> <n>` — ahead of the hand-over it exits 1 at epoch 2, on `no hand-over`. After
  the driver's own `run_unlease` it exits 0 at that same epoch and names the landing.
- AC3 — `--deploy close` — after that hand-over, a raw record of epoch 1 is put atop the lease's chain, whose history still names
  the landing at epoch 2. The close exits 3 on `forged · handover-epoch`, `2 is above the lease's epoch 1`. With the tip put back
  the same field lets the close pass and record its transition.

Both closes were asked of `deploy_items.py` in the case's own process, which is what the driver's `--deploy close` runs.

**Which grant each plant needs.** A plain push grant on the remote, for both, and no session and no door of the kits. The first is
one push to `refs/gov/landing/<sha>`, which replaces a record that has no parent, so the push is forced. The second is one push to
`refs/gov/leases/<slug>/build`. It is a fast-forward, so a remote that refuses forced pushes takes it.

**The failing side.** With the compare of the lease's history cut out of `check_handed_over`, AC1 read MISSED: the close printed
`carried · epoch 2 ≥ 2` and went on to the next term. So did the check of DEPL-dShippedRelease-123 AC3 at the record's own epoch.
With the compare of the lease's epoch cut out, AC3 read MISSED, and that close exited 0. Under each cut the rows of
`check_handover_term` that plant the same state missed too, and nothing else did. Each cut was made in the memory of one scratch run,
and no file of the tree changed.

**Found answered.** The compares of section 2 stand in another shape since DEPL-dShippedRelease-123, whose one reader answers for the
term and for the act.

- The third compare of S3 was already asked in the case's process, over planted answers of the lease and its history, by
  `check_handover_term`. The plant here is the first to reach it over a real lease.
- `engine-handover-forged` already refuses a raw epoch by the history alone, over a second landing and a lease that was handed over
  once. The plant of S1 is the state it leaves out: the landing of the run that still holds the lease, whose history holds no
  hand-over at all.

**What it cost.** No case was added to the leg, no walk through the driver was added and no ceiling moved. The world of the late close
gained two closes in the case's process and one ask of the driver.

**Owed.** The legs of section 7, the leg `deploy items` whose fixture this is, `check_roles.py`, and the RED and the green of the
`New arm:` line, all at the close.
