# DEPL-dShippedRelease-58 — acceptance ledger

**Serves:** log DEPL-dShippedRelease-58
**Caused-by:** DEPL-dShippedRelease-58

The builder pass of 2026-12-27, node d. It ran no merge bar, no self-test and no gate leg but the naming lexicon. The
criteria over a landing were seen through `deploy_fixture.py --case <name>`, over a bare remote and its clones,
`RUN_CLAIMS` on.

**Evidences:** DEPL-dShippedRelease-58
- AC1 — `engine-to-land` — `--deploy parents fixture` over a held parent exits 3 and prints `awaiting`, and
  `run_deploy_items` from after `item.deploy.mandate` to the landing runs that verb and stops on its exit 3.
- AC2 — `engine-land-order` — the order read from the verbs guide names `--deploy land <slug>` between `--close` and
  `--landed`; the landing made by it leaves the build's entry on the queue ref, then its exit row.
- AC3 — `python supervise.py --check-adapters` exits 0 printing `0 refused`, and `check-wired` finds each command item of
  `step.deploy` served by exactly one row whose `run` ends in that item's `--deploy` verb.
- AC4 — `python deploy_items.py check-wired` exits 0 in this tree and prints `item.deploy.released · unarmed · owed
  DEPL-dShippedRelease-5`. In a scratch copy with the `deploy-notify` row taken out it exits 1 naming
  `item.deploy.notify`, and with `owed` planted on the `deploy-current` row it exits 1 naming `item.deploy.current`.
- AC5 — `engine-recommend-rewalk` — after a landing, `--deploy recommend fixture` run twice adds one commit to the branch,
  holding one recommendation record, its trailer `Pass: none`, and the tree is clean; `--deploy snapshot fixture` then
  commits its card.

`engine-landed` walks the item twice inside a whole walk: the one records landing holds one recommendation, and the second
walk lands nothing.

Seen to fail: the checks of AC2 read MISSED with `LANDER --land --slug <slug>` put back in the guide's order. The checks of
AC5 read MISSED with the read of an existing record emptied, the snapshot and the records landing then refusing the staged
record. `check-wired` over the point registry of d05c6af110 names `parents`, `land`, `recommend` and `released`.

**Owed.** The hook refuses `--all` to this role, so the leg `deploy items` is owed its own reading, and the `New arm:` line
its RED, the guide's order with the plain lander, and its green, at the close. So is the unattended driver's suite, over
the form line, the dark row of `recommend` and its two refusals; each message was read off the driver by a probe.
