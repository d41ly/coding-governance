# DEPL-dShippedRelease-80 — acceptance ledger

**Serves:** log DEPL-dShippedRelease-80
**Caused-by:** DEPL-dShippedRelease-80

The builder pass of 2026-12-28, node d. It ran no merge bar, no self-test, no suite and no gate leg but the naming lexicon. Each
criterion was seen by one case run alone, over a bare remote and its clones, `RUN_CLAIMS` on. The three case names below are
other names of `landing-written`, whose landing is made by this tree's own lander.

**Evidences:** DEPL-dShippedRelease-80
- AC1 — `python deploy_fixture.py --case review-first-walk` — the record is the one `--deploy record` wrote, its `review` at
  `unfired`. `--deploy review`, through the driver, exits 0 and prints two lines, neither of them a trigger's, and
  `read-landing` in the other clone prints `review<TAB>not-placed · review.deploy=opt-in`.
- AC2 — `review.deploy = "owed"` — held by the landed commit itself, over a second record that `--deploy record` wrote. The first
  `--deploy review` exits 3 and the log holds one `--trigger` with the cause `owed`. The second exits 3 on `pending · fired
  already` with the pin of the first, and the log is as it was.
- AC3 — `--case review-field-corrupt` — over the landing that owes a review, `review: lgtm` is planted. The verb exits 2 and names
  `lgtm`, the log holds no `--trigger` and the record's ref never moved.
- AC4 — `--case review-no-record` — over that same landing with no ref the verb exits 1 and prints `absent`, and with a dead
  remote it exits 2 and prints `dead probe`. A record that is refused is exit 1 too. The log holds no `--trigger` in any of them.

The row test of S1 was read in the world of `engine-walk`: a landed commit whose policy has `review.deploy` at `off` and a
`review.breakpoints` member before `item.deploy.notify` places a review with the cause `placement`, and the row is named
`breakpoint`.

S1, S2 and S3 stood already, built by DEPL-dShippedRelease-60, so no product code changed. No case was added to the leg and no
ceiling moved. `landing-written` takes about twice what it took, so it moves up in the order the cases start in.

The RED reading of section 7's arm, the `pending` arm read ahead of `unfired`, is the main loop's at the close.
