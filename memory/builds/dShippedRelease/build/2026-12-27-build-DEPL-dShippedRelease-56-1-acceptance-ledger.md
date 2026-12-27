# DEPL-dShippedRelease-56 — acceptance ledger

**Serves:** log DEPL-dShippedRelease-56
**Caused-by:** DEPL-dShippedRelease-56

The builder pass of 2026-12-27, node d. It ran no merge bar, no self-test and no gate leg but the naming lexicon. Each
line below was seen through `deploy_fixture.py --case <name>`, over a bare remote and its clones, `RUN_CLAIMS` on. The bar
of each landing is a start record begun now, which the core item reads as running.

**Evidences:** DEPL-dShippedRelease-56
- AC1 — `engine-core-running` — with no landing record, `--deploy run` runs the core item, then the record item, and exits 3
  on `item.deploy.core · held`. `read-landing` in the other clone prints `core` as `pending`.
- AC2 — `engine-core-running` — with a red planted, the walk run again exits 0, and `read-landing` in the other clone prints
  `core` as `red` and `patch-key` equal to what `derive_red_key` answers. The remote holds one ref under
  `refs/gov/landing/`. That walk is `run_deploy_items` over the driver's own verbs, ended before `item.deploy.distill`.
- AC3 — `engine-core-killed` — the walk of the session that landed is killed, every process of it, while the remote holds the
  push of the record open. `read-landing` in the other clone prints `core` as `pending`. Once that clone's session took the
  build over and the verdict is green, its `--deploy run` prints `already recorded` and ends on `walked`.

`engine-walk` reads the rule over planted exits, with no process: a core item that exits 3 has the record item run after it
and the walk still stops held on the core, whatever that record item exits; a core item that exits 2 has nothing run after
it; and an exit 3 of `notify` passes nothing.

The check of AC1, the check of AC3 on the killed walk and the two of `engine-walk` on a held core each read MISSED over the
tree at 8fd74db5dc, whose walk has no such map. The check of AC2 reads MISSED with the core item of the second walk stubbed
to do nothing.

**DEPL-dShippedRelease-153.** The share of a case that builds its world was measured first, by the processes each call
starts: the calls of the driver, the lander and the kits take nearly all of it. What was cut, and the check lines compared
before and after, are in deviation records of this unit and in the pass commit. No check line is gone.

**Owed.** The hook refuses `--all` to this role, so the leg `deploy items` is owed its own reading, and the `New arm:` line
its RED, the map emptied, and its green, at the close. So is the lander's suite, over the log its `--post-merge` looks for.
