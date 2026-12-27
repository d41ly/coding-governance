# DEPL-dShippedRelease-95 — acceptance ledger

**Serves:** log DEPL-dShippedRelease-95
**Caused-by:** DEPL-dShippedRelease-95

The builder pass of 2026-12-28, node d. It ran no merge bar, no self-test, no suite and no gate leg but the naming lexicon. Each
criterion was seen by one case run alone, over a bare remote and its clones.

**Evidences:** DEPL-dShippedRelease-95
- AC1 — `python deploy_fixture.py --case engine-two-runs-late-close` — a spec run lands with a red core, and its build run holds
  the build lease one epoch on, with a live unit lease and a mail ref of its own. The close is held on `check_core_settled`, past
  the line `check_unleased — carried · epoch 2 ≥ 1`. With the core green its record reaches the default branch, `deploy.close`
  records row T3, `deploying` to `landed`, and no ref of the build run moved.
- AC2 — `handover-epoch<TAB><n>` — after `deploy.unlease` the last line `read-landing` prints is that field at the epoch the lease
  was released at, read by `--case engine-two-runs-queue` in the clone that did not write it. In `engine-landed`, whose landing
  tombstoned, it prints `-`.
- AC3 — `--case engine-unleased-dead-probe` — another name of the case of AC1. With the remote gone `--deploy close` exits 3 and
  says `dead probe`. So does the close over a live remote whose lease holds the epoch `2x`. The term itself, asked in the case's
  process over planted lines, reads `0`, `02`, no epoch, an exit of its own and `lease — off` the same way.

In the case of AC1 the closer is killed between the hand-over and the write of its epoch, and the build run takes the lease after
that. The close is then held, naming that run's two leases and the command to run, which is the reading the failing case of
section 7 would give. `--deploy unlease` from the first session writes the first epoch and not the lease's own, prints
`already handed over`, and leaves the build run's leases and mail where they were; `notify` posts nothing there. A scratch probe
ran the whole walk, `--deploy run`, over the same state: it reached the close, wrote that epoch and moved no lease.

DEPL-dShippedRelease-161 was driven in `engine-landed`: a unit lease that already reads `released` when the landing defers
nothing stays so, and the walk reaches its close. DEPL-dShippedRelease-159 was read off `write_close_commit` over a staged
record: `--deploy land` with the claims on, the lander alone with them off and where no loop kit resolves.
DEPL-dShippedRelease-164 was tried against the other build's file at a7454533e9 in a scratch clone: the two reads merge under
two names, and that build's plant `list-pinned-rev` holds.

A landing record written before `handover-epoch` was a field is answered `refused`, `it has the missing field(s)
handover-epoch`, by `landing-forged`. The new rows of the driver's suite were run by a scratch probe that sources the driver;
the suite itself was not run.
