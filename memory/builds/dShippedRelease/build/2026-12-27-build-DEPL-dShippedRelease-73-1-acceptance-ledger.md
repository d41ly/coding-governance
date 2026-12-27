# DEPL-dShippedRelease-73 — acceptance ledger

**Serves:** log DEPL-dShippedRelease-73
**Caused-by:** DEPL-dShippedRelease-73

The builder pass of 2026-12-27, node d. It ran no merge bar, no self-test and no gate leg but the naming lexicon. Both
criteria were seen by one case run by name, over a bare remote and its clones, under a landed `review.deploy = "owed"`.

**Evidences:** DEPL-dShippedRelease-73
- AC1 — `python deploy_fixture.py --case review-forged-not-placed` — another name of `engine-two-runs-queue`. With `not-placed · x`
  on a green landing whose lease is over, the close exits 3 on `held · check_landing_review · forged`, and so it does with the
  very value the verb writes where nothing is owed.
- AC2 — `--case review-forged-disposed` — the same case. `disposed · 0 finding(s)` with a report that is nowhere, and with the
  build's README, which holds no verdict, each exits 3 printing `forged`. With the report the first landing brought to the
  default branch the field passes, and `--deploy close` of the driver lands the transition.

The forged closes were asked of `deploy_items.py close` in the case's own process, which is what the driver's verb runs, and the
passing one through the driver. The landing that brings the report was walked in the same case: its records landing is not held
for want of the report, though no tip holds it yet, and a close asked before that landing reads `forged`.

The placement at the landed commit was read in two worlds. In `engine-walk` one policy gives no review at a commit whose unit is
Tier-1 and one at the next, whose unit is Tier-2, with the later one checked out both times. In `engine-records` a review owed
since the landing leaves its honest `not-placed` as it was, and the late close lands. `engine-landed` and `engine-close` held too.

The spellings of a report's path were read in the process of `engine-walk`, and `core-routes` saw `dispose-landing` refuse one
with nothing filed.

The staged break of section 7 is the main loop's at the close.
