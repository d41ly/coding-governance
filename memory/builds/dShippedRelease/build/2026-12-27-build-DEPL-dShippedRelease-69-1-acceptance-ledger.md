# DEPL-dShippedRelease-69 — acceptance ledger

**Serves:** log DEPL-dShippedRelease-69
**Caused-by:** DEPL-dShippedRelease-69

The builder pass of 2026-12-27, node d. It ran no merge bar, no self-test and no gate leg but the naming lexicon. Every
criterion was seen by one case or one plant run alone, the lease ones over a bare remote and its clones, `RUN_CLAIMS` on.

**Evidences:** DEPL-dShippedRelease-69
- AC1 — `python deploy_fixture.py --case engine-two-runs` — another name of `engine-two-runs-queue`. A landing whose units all
  read DEFERRED is made by this tree's own lander, and `--deploy unlease` prints `build lease released`. The lease of a
  deferred unit reads `released` too, and that of a unit the landing did not defer reads `landed`. The build run then acquires
  the build lease from the other clone and another session, one epoch on.
- AC2 — `python deploy_fixture.py --case engine-two-runs` — `check_unleased` answers `unleased` over that released lease,
  `--deploy close` prints `close — fixture · closed`, and the default branch holds row T3, which the records landing of
  `deploy.unlease` carried. Asked again `unlease` prints `already handed over`, and `notify` posts nothing.
- AC3 — `python deploy_fixture.py --case engine-unlease` — another name of `engine-landed`. A build with no DEFERRED row ends on
  its tombstone, and `--lease acquire build fixture` exits 1 with `lease refused — tombstone`.
- AC4 — `python budget.py --fixture --plant patch-of-patch` — `resolve_budget_root` answers the root for all three builds, by
  their claims and by their READMEs alone, and `origin --build` of the last prints it. Two claims that name each other are
  refused with both slugs in the line, and so is a chain past `ROOT_STEPS`.
- AC5 — `python budget.py --fixture --plant release-retry-cause` — the draw writes one row with that cause, and `no-such` is
  refused, its line listing `release-retry`.
- AC6 — `python deploy_fixture.py --case lease-draw` — over a planted tombstone the draw exits 0, `--lease status` reads
  `landed` at the hold's epoch, and the tip is one commit on the hold with the row as its `draw` key. Another session's draw
  and two malformed rows are refused with the tip where it was.
- AC7 — `python deploy_fixture.py --case draw-absent-ref` — another name of `lease-draw`. On a closed build with no lease the hold
  reads `held` at epoch 1 on no parent, on a live README the act exits 1 naming `OPEN`, and with no README it exits 2
  naming `no-root`.
- AC8 — `python placement.py --fixture --plant patch-landing-origin` — a `patch` of a live build passes `check` where the
  runtime kit answers `ratifies · landing` for that request, and is refused `not terminal` for `cadence`, for another request,
  for more words and for an empty answer. A kit that fails, and one that is absent, keep the same rule.

The same case drives a draw and a minted hold whose lease another writer moved between the read and the push. Each reads
`epoch-fence · … lost the race`, and the other writer's commit stands. It also draws on a build whose tombstone only this
node's feed holds, and on one that holds only an older driver's claim.

A close that comes due after the hand-over was driven by a scratch probe, one unit CLOSED and one DEFERRED. `check_unleased`
passes, and the lander then refuses: `--records-after-close refused for 'fixture', so nothing was pushed (exit 1): its build
lease reads 'released', not terminal`. The driver prints `records — held · the lander's --land exited 1` and exits 3, and that
stands until DEPL-dShippedRelease-94 lands. The same probe ran `unlease` over a landing the clone lacks and over a reader
that crashed: each exits 2 with the lease where it was.

The rows the driver's suite gains were read off this tree's driver by a scratch probe that ran the same acts. The suite itself
was not run. The first run of `lease-draw`, an act a process, took over three times what one process for all of them takes.
`engine-two-runs-queue` gains one records landing through the lander, which is its dear step. `engine-records` held after
the change too, as the other case that walks `deploy.unlease` by hand.

The records of this pass read `Made-by: owner`. The build's lease read `stale` when they were written, so the record door
minted them under the session rule.
