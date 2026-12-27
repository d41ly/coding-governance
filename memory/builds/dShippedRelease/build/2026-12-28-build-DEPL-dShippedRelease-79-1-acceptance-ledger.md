# DEPL-dShippedRelease-79 — acceptance ledger

**Serves:** log DEPL-dShippedRelease-79
**Caused-by:** DEPL-dShippedRelease-79

The builder pass of 2026-12-28, node d. It ran no merge bar, no self-test, no suite and no gate leg but the naming lexicon. Each
criterion was seen by one case run alone, over a bare remote and its clones, `RUN_CLAIMS` on.

**Evidences:** DEPL-dShippedRelease-79
- AC1 — `python deploy_fixture.py --case review-initial` — another name of `landing-written`. The landing is made by this tree's
  own lander and recorded by `--deploy record`, and `read-landing` in the other clone prints `review<TAB>unfired` and
  `distill<TAB>pending`, with `core` at `pending` too.
- AC2 — `--case review-trigger-fails` — another name of `core-routes`. The landed commit itself holds `review.deploy = "owed"`, and
  the driver's own call of `--trigger` meets a stub that exits 1. `--deploy review` exits 1 and prints the stub's line alone,
  `read-landing` still prints `review<TAB>unfired`, and the record's ref never moved.
- AC3 — `--case review-close-unfired` — another name of `core-routes`, over that same record once the build's lease reads `landed`.
  `--deploy close`, through the driver, passes the terms ahead of the review's with nothing planted for them, exits 3 and prints
  `held · check_landing_review · unfired`. Neither stream holds `forged`.

That a refused trigger stops the walk with its own exit, the second half of S2, was read in the world of `engine-walk`: no item
after the landing review runs, and the last line is `landing review · stopped · exit 1`.

S1, S2 and the close line of S3 stood already, built by DEPL-dShippedRelease-60, so no product code changed. The new checks sit in
the worlds of cases that were there, so no case was added to the leg and no ceiling moved.

The RED reading of section 7's arm, `review: pending` written at the record, is the main loop's at the close.
