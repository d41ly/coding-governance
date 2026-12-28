# DEPL-dShippedRelease-134 — acceptance ledger

**Serves:** log DEPL-dShippedRelease-134
**Caused-by:** DEPL-dShippedRelease-134

The builder pass of 2026-12-28, node d. It ran no merge bar, no self-test and no gate leg but the naming lexicon. Each case was run
alone by `--case`, over a bare remote, two clones, `RUN_CLAIMS` on, a stub engine and a stub verify.

**Evidences:** DEPL-dShippedRelease-134
- AC1 — `python release_fixture.py --case pick-stale-clone` — found answered for a clone that is only behind: it lacks the newest
  released commit, reads the remote's own line, and prints `nothing · stopped at` that commit. With the default branch rewritten,
  so that two later releases of `staging` are off the line and an older `verified` one is on it, the tick of the clone prints
  `nothing · dead probe`, one of the two commits, which this clone lacks, and `off this clone's line`, with one more like it.
  It exits 2, runs no `promote` there, and the lease reads `released`.
- AC2 — `python release_fixture.py --case pick-stale-clone` — in the same tick `production`, whose only release is on a commit
  the clone lacks, prints the same line and runs no `promote`, though the environment before it has a commit to offer: the one
  `promote` the case records is for `edge`, whose releases are all on the line.
- AC3 — `python release_fixture.py --case route-stale-clone` — the branch is rewritten between a red promotion and its rollback,
  the newer verified commit off the line and an older one on it. `rollback-and-ask` prints `rollback · dead probe` with the newer
  commit, ends `halted`, raises one `release-halted` item and asks the engine for no `rollback`. The next tick records it and raises
  no second one.

**What a person does.** The same case acts on the printed line: with the commit put back on the branch, the tick stops at it as before,
and with each ref the lines named deleted by `git push --delete`, the next tick releases the newest landing into all three.

**The read of one record.** `--case record` drives `release.py read` over a `git log` that fails once, which reads the record, exit 0, and
over one that fails twice, which prints `dead probe` with git's exit and its last line, exit 2.

**Each new check against a break**, one rule undone in memory at a time. `pick-stale-clone` and `route-stale-clone` missed with a release
off the line dropped, where the tick promoted over it and the route rolled back to the older commit, and with it refused only
where no other release is on the line. `pick-stale-clone` missed with a stray release refused in every environment. `record` missed with
the record's text asked for once. The leg `integrations release` is OWED its reading at the close.

**The landed cases that share the walk.** `pick`, `pick-floor`, `pick-stop`, `pick-dead-read`, `route-dead-read`, `on-fail` and `record`
held after the change.
