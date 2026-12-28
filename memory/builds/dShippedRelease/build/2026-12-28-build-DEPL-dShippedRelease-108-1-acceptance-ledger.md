# DEPL-dShippedRelease-108 — acceptance ledger

**Serves:** log DEPL-dShippedRelease-108
**Caused-by:** DEPL-dShippedRelease-108

The builder pass of 2026-12-28, node d. It ran no merge bar, no self-test, no suite and no gate leg but the naming lexicon. Each
criterion was seen by one case run alone, over a bare remote and its clones, `RUN_CLAIMS` on. `review-first-walk` is another
name of `landing-written`, whose landing is made by this tree's own lander, in the documented order.

**Evidences:** DEPL-dShippedRelease-108
- AC1 — `python deploy_fixture.py --case review-first-walk` — the landing is walked by `--deploy run` at the default policy, and
  nothing in the case calls the review verb over it. The walk exits 0. Between `item.deploy.recommend` and `item.deploy.notify`
  it prints `review — <sha> · not-placed · review.deploy=opt-in`, no line of a trigger is in its output, and `read-landing` in
  the other clone prints that field. Its `--deploy close` prints `not placed` and `closed`, and the default branch holds the
  transition of the landing.
- AC2 — `review.deploy = "owed"` — held by the landed commit itself, in the same case. `--deploy run` exits 3 on `landing review ·
  held`. Its output holds one line of the driver's own `--trigger`, no line of `item.deploy.notify`, and the hub no mail of the
  build, whose lease is live and which has a dependent to tell.
- AC3 — `--deploy run <slug> --to-land` — after the prepare and ahead of the landing the walk exits 0 on `walked to the landing`.
  It names `item.deploy.current`, `item.deploy.mandate` and `item.deploy.parents`, and no line of it speaks of a review.

S1, S2 and S3 stood already, built by DEPL-dShippedRelease-14, so no product code changed.

Three staged breaks of the walk, made together in this pass and taken out again, turned the checks red, each its own. With the
step keyed on the row that `read_review_cause` answers, the default left `review` at `unfired` and the close held, which missed
both checks of AC1. With the review placed after the notice AC2 missed, and with it ahead of the landing AC3 did. The RED
reading of section 7's arm is the main loop's at the close.

No case was added to the leg and no ceiling moved. `landing-written` now holds two walks after a landing and one ahead of it, and
takes over three times what it took. It stays well under the longest case, and starts fourth in the order.
