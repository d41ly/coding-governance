# DEPL-dShippedRelease-124 — acceptance ledger

**Serves:** log DEPL-dShippedRelease-124
**Caused-by:** DEPL-dShippedRelease-124

The builder pass of 2026-12-28, node d. It ran no merge bar, no self-test and no gate leg but the naming lexicon. Each case was run
alone by `--case`, over a bare remote, two clones, `RUN_CLAIMS` on, a stub engine and a stub verify. A case kills the remote by
moving the bare repository away, before the tick or at the one driver call it names.

**Evidences:** DEPL-dShippedRelease-124
- AC1 — `python release_fixture.py --case pick-dead-read` — over four green landings, the first `verified` and the last
  `rolled-forward`, the remote gone for the read of the records leaves `nothing · dead probe` with the reason, exit 2, no
  `promote`, and the lease `released`. Gone from that read on, the same line stands, a line ahead of it says that the release of the
  lease is queued, and the hub's lease reads `live`. Gone between the records and the core verdict of a later landing, it
  prints that line and names the verdict. Gone before the tick, it is refused at the lease.
- AC2 — `python release_fixture.py --case pick-never-fetched` — another name of `pick-dead-read`. The second clone holds no ref
  under `refs/gov/release/` nor of its cache. Its tick prints `nothing · stopped at` the `rolled-forward` commit, and the two
  landings under that one are green and unrecorded.
- AC3 — `python release.py read <sha> <E>` — run by the same case. It exits 0 with the record, 1 printing `absent`, and with the
  remote killed 2 printing `dead probe`, both for the commit whose record this clone had fetched and for the one with none. A
  read cut off at its bound answers `dead probe` too.
- AC4 — `python release_fixture.py --case route-dead-read` — `rollback-and-ask` with the remote gone at the read of the verified
  commit ends `halted`, raises one `release-halted` item and asks the engine for no `rollback`. With the remote gone for all of
  the route the item cannot be posted and nothing is recorded, and the next tick, the remote back, ends the same way.

**The owner's resume.** After the first halt the item is answered `resume`. A tick that cannot read the halted landing, and one that
cannot read the mailbox, each print `nothing · dead probe`, with no `skip` and no pick. What this does not drive: the driver answers
a mailbox read from this clone's copy where the remote does not answer, so a remote that goes away between that landing's read and
the mailbox can leave an answer of another node unseen. The tick then prints `skip · halted at`, and promotes nothing.

**Each new case against a break**, one line undone in memory at a time. `pick-dead-read` missed with the dead read taken for no
records, where the tick picked and promoted the commit rolled forward; with the records read from the clone's cache alone; and with
the failed release of the lease put in place of the reason. `route-dead-read` missed with the dead read taken for no records, and
with the halt not kept, where the next tick rolled back. The leg `integrations release` is OWED its reading at the close.

**The landed cases that share the walk.** `pick`, `pick-floor`, `pick-stop`, `on-fail` and `record` held after the change.
