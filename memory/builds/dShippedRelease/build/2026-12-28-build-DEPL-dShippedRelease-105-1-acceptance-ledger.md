# DEPL-dShippedRelease-105 — acceptance ledger

**Serves:** log DEPL-dShippedRelease-105
**Caused-by:** DEPL-dShippedRelease-105

The builder pass of 2026-12-28, node d. It ran no merge bar, no self-test and no gate leg but the naming lexicon. Each criterion
was seen by its own case, run alone: the engine's over stub daemons on a scratch PATH, the release program's over a bare remote,
two clones and a stub engine whose planned exit 5 changes what it holds.

**Evidences:** DEPL-dShippedRelease-105
- AC1 — `python compose_systemd.py --fixture --case restart-fails` — under each host kind a restart that exits 1 and one that
  exits 0 and leaves the deployment down each make `promote` exit 5 with `swap written · restart failed` and why, the whole line
  compared. The override stays and names the new image. A `rollback` whose restart fails exits 5 too. A daemon that falls silent
  after the swap exits 4, its line saying `swap written`.
- AC2 — `python release_fixture.py --case promote-restart-fails` — the engine is asked to promote once and no verify runs. The
  release record's `route` key and its outcome are those of `deploy.on-verify-fail` under each of its values, and no
  `release-retry` item is raised. Under `rollback-and-ask` the rollback names the id read again, once that of the new deployment,
  down, and once that of the old one, still running, and the verified commit is what the engine then has written.
  `--case promote-restart-fails-taken` shows a holder that was taken over read the next holder's id and roll nothing back.
- AC3 — `python release_fixture.py --case promote-restart-fails-first` — an environment with no verified commit ends `halted` under
  `rollback-and-ask` with one `release-halted` item, and the next tick skips it. A `rollback` that exits 5 ends `halted` the same
  way, after a promotion that does not run and after a failed verify, and so does an engine that cannot say what is there.

**Each refusal of the host script.** A scratch probe drove every place where the host script refuses, through the engine's own
command line, those of its argument check aside. Each one before the write exits 2 with the file and the swaps as they were. After
it, the places that a swap can still reach exit 5 with the file changed and `swap written` in the line, but for the two of a
service that the key does not name and a daemon that is silent, which exit 4 with the same words.

**Each new arm against a break.** With one line of the host script undone at a time, `restart-fails`, `lock-released`,
`two-services`, `first-deploy` and `unreadable` missed, and held again with it restored. With one line of the release program
undone in memory, the cases missed for exit 5 read as exit 2, for a rollback over the id of the pick, for a target that still runs
taken for a rollback done, and for the lease not read after the id. The legs' own readings are the main loop's.

**An exit the table does not hold.** `promote-restart-fails` plants exit 6, which is unreachable and tried again, and exit 5 from
`read-current`, which stops the pick as unreachable.

**The landed cases that share the stubs.** `on-fail`, `no-cas` and `stale-rollback` of the release program held after the change,
and so did the engine's cases that swap.
