# DEPL-dShippedRelease-4 — acceptance ledger

**Serves:** log DEPL-dShippedRelease-4
**Caused-by:** DEPL-dShippedRelease-4

The builder pass of 2026-12-27, node d. It ran no merge bar, no self-test and no gate leg but the naming lexicon. Each
line below names the fixture case it was seen through, `deploy_fixture.py --case <name>` where no other program is named,
over a bare remote and its clones, `RUN_CLAIMS` on.

**Evidences:** DEPL-dShippedRelease-4
- AC1 — `engine-walk` — over planted needs that move `notify` ahead of `record`, the walk runs `core`, `notify`, `record`. A
  planted exit 3 from `record` stops it with exit 3, and run again it reaches `close`. A planted stand-in row prints
  `stand-in`, and `recommend` and `released` print `unarmed` with their owners. The driver's own two lists say which items
  it runs. The real walk, over real verbs, is AC5's and AC9's.
- AC2 — `engine-walk` — a prepared merge with a green tree reads `current`, exit 0, at `refs/gov/comparison/<sha>`, and asked
  again writes nothing. With no verdict, and after main moves, it reads `stale`, exit 1. Under `build-tip` the merge's own
  side reads `current` on a moved tip, `mode build-tip`.
- AC3 — `engine-walk` — under `plan-only` a build whose README is on main passes and one the run made does not, exit 1. A
  placed patch answers by its ratification. Under `three-gates` and `every-stage` it exits 1, and 0 once a disposition
  record of `item.deploy.mandate` stands.
- AC4 — `engine-records` — after a landing by the lander, `notify` prints `already posted` and moves no ref. With the notice
  taken off the remote it posts one, and the walk then prints `already posted`.
- AC5 — `engine-records` — the walk leaves one first-parent landing on main, its paths all in the build folder, with a card,
  the mailbox copies and a transition, and one ref under `refs/gov/landing`. A second walk moves neither main nor the lease.
- AC6 — `engine-records` — each copy on main reads `**State:** undisposed`, and main moved before a mail ref went. With the
  landing ticket another build's, `--deploy unlease` exits 3, the mail ref and the live lease as they were. So it does with
  a copy that git ignores: there is nothing to land, and the copy is looked for on main and is not there.
- AC7 — `engine-records` and `engine-landed` (`engine-order` in the spec) — by the remote's own log of the ref writes of a passing `--deploy unlease`, the lease's last write follows the
  last mail ref's deletion. `--unlease` of a second build prints no `records —` line and main does not move.
- AC8 — `engine-landed` — a renewal queued offline before the close prints `yield` at `--lease flush` and the lease does not
  move. `--lease acquire build` prints `refused — tombstone`, `--lease prune build` exits 1, and the ref still resolves.
- AC9 — `engine-landed` — `--claims` reads `live` after `--landed`, whose last line is `next: --deploy run <slug> <sha>`. Once the
  other clone's sightings of the lease are aged, `--lease take-over` succeeds there under another session, and that
  session's walk reaches `deploy.close`.
- AC10 — `engine-close` — each term planted false exits 3 by its name with HEAD unmoved. A red nobody filed and a filed one
  not yet green each hold `check_core_settled`. With every term true the transition is recorded, `deploying -> landed`, with
  `release-outcome`, and once. `--close` in the same clone records none.
- AC11 — `engine-close` — the held close declares `core-settled` on `refs/gov/core-verdict/`. A planted verdict wakes it, the
  close runs again and the wait is open with fewer seconds. With `flow.wait-ceiling` at 0 two sweeps raise one owner item,
  and the close asked again declares none.
- AC12 — `supervise.py --check-adapters` — it exits 0. `render_adapter_argv` over the row that serves `deploy.close` gives
  `--deploy close <slug>`, and refuses the row where no build is given. `read_stand_ins` over the definition names none of the
  six items. `record_kinds.py --write` rendered the `comparison` row. The two gates the criterion names are the close's.
- AC13 — `engine-landed` and `engine-close` — `--claims` reads `live` after `--landed` under `in-place` and under `primary`.
  `write_settle_claim` is not changed; the suite's own arm reads its `released`.
- AC14 — `door_fixture.py --case closing-build` — alone it prints `build lease withdrawn`, and over a `landed` tombstone
  `already closed` with the ref unmoved. With `--verb deploy.record` the delete exits 2, `not-closing-verb`. With `--verb
  deploy.unlease` the ref is deleted. `grep -c` of the retired line prints 0.
- AC15 — `waits_fixture.py --case woken-twice` — a wait on `refs/gov/core-verdict/` wakes, its lease `run/wake/<wait id>`
  reads `landed`, and declared again it wakes under `<wait id>-2`. `--on refs/gov/remote/` exits 2 with no wait written.

NOT OBSERVED here: the late copy of a transition whose build lease is over already. The lander's fence refuses that lease,
so `--deploy close` holds with the transition committed on the run branch, which is DEPL-dShippedRelease-68's to land.
