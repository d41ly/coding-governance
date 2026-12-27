# DEPL-dShippedRelease-123 — acceptance ledger

**Serves:** log DEPL-dShippedRelease-123
**Caused-by:** DEPL-dShippedRelease-123

The builder pass of 2026-12-28, node d. It ran no merge bar, no self-test, no suite and no gate leg but the naming lexicon. Each
criterion was seen by one case run alone, over a bare remote and its clones, `RUN_CLAIMS` on.

**Evidences:** DEPL-dShippedRelease-123
- AC1 — `unattended.sh --deploy field <sha> handover-epoch 0` — `--case landing-field-guard` runs it, and the same for
  `record-epoch`. Each exits 2 and says that the key is not settable, `read-landing` still prints `handover-epoch<TAB>-`, and
  the ref never moved.
- AC2 — `python deploy_fixture.py --case engine-handover-forged` — another name of `engine-two-runs-late-close`. Beside the live
  build run a raw record holds `handover-epoch: 0` beneath `record-epoch: 3`, and `read-landing` prints both. `--deploy close`
  exits 3 on `forged · handover-epoch`, and so it does over `handover-epoch: x`.
- AC3 — `--deploy close` — the same case, over a second landing that handed nothing over. The epoch at which the first landing did
  hand the lease over is `forged` beneath a later `record-epoch`. It is `forged` again with that bound moved down to it, where the
  lease's history alone refuses it. With the remote gone the close exits 3 and says `dead probe`.
- AC4 — `python deploy_fixture.py --case engine-two-runs-late-close` — with the build run live one epoch on, the honest close
  passes the term, records row T3 and moves no ref of that run. The field equals the epoch a record of that landing says, asked
  after the build run took the lease.

The term was also asked in the case's process over planted pairs. An epoch past the lease's own, `-1`, `01`, an empty one, one of
forty digits and a `record-epoch` that is no epoch are each `forged`. A lease or a history that does not read is a dead probe. A
raw record whose field is empty is `refused` before the term, which holds the close too (`--case landing-forged`).

`record-epoch` as `--deploy record` writes it was read in `landing-written`, over a held lease, in `landing-takeover`, over none, and
in `engine-landed`, by the walk. `--lease released` was asked in one driver process at the epoch of the hand-over and at the next.
Its other exits, and the two refusals of the door, are rows of the driver's suite, run by a scratch probe that sources the driver.

The new checks sit in the worlds of cases that were there, so no case was added to the leg and no ceiling moved.

A landing record written before `record-epoch` was a field is answered `refused`, `it has the missing field(s) record-epoch`. The
remote was asked for `refs/gov/landing/*` on 2026-12-28 and holds none.
