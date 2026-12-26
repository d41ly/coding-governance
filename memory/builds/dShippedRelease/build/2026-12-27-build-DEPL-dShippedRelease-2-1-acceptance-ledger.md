# DEPL-dShippedRelease-2 — acceptance ledger

**Serves:** log DEPL-dShippedRelease-2
**Caused-by:** DEPL-dShippedRelease-2

The builder pass of 2026-12-27, node d. It ran no merge bar, no self-test and no gate leg but the naming lexicon. The
cases below were seen through `deploy_fixture.py --case <name>`, over a bare remote and two clones with `RUN_CLAIMS` on.

**Evidences:** DEPL-dShippedRelease-2
- AC1 — `distill-unarmed` — `--deploy distill` ends on `distill: unarmed · stand-in dScopedBuild · <sha>`, exit 0, and
  `read-landing` in the other clone prints that value on the `distill` line. A landing with no record exits 1, `absent`,
  and one of another build exits 2; neither moves a ref.
- AC2 — `distill-empty-join` — `check-distill` exits 1 with `empty join read green` over a record whose field reads
  `confirmed`, `pending` or an unarmed line of another commit, and exits 0 over the item's own line. With the item changed
  to write `distill: confirmed`, its own read-back refuses it.
- AC3 — the row `item.deploy.distill` of `tools/loop/loop.toml`, read with `grep` — `unarmed` routes to
  `item.deploy.recommend`, and no route of the row reads `transition`.
- AC4 — `distill-idempotent` — run three times from two clones, the item writes one commit and the tip stays.
- AC5 — `distill-no-reader` — over the definition less its `item.build.distill` stand-in, the record reads
  `unarmed · no join reader · <sha>` and a `NOTE` names dScopedBuild. A field reading `confirmed` is still refused.
- AC6 — `loop_table.py check` exits 0 with the one line `loop: stand-in item.build.distill · dScopedBuild`, and none for
  `item.deploy.distill`.

`distill-empty-join` reads MISSED with the unarmed test cut out of `check_distill_field` in a scratch process.

**DEPL-dShippedRelease-153.** `run_every_case` was driven over stub cases: one that crashed, one that exited 0 with no
closing line, one that hung with a child of its own, and one that missed. Each was named, each case's lines stood whole and
in the declared order, and the run ended on the count and exit 1. The real cases, run three at once by `--case` in temp
directories of their own, made the checks they make alone and held, and each left its directory empty.

**Owed.** The hook refuses `--all` to this role, so the leg `deploy items` is owed its own reading, and the `New arm:` line
its RED and its green, at the close.
