# DEPL-dShippedRelease-60 — acceptance ledger

**Serves:** log DEPL-dShippedRelease-60
**Caused-by:** DEPL-dShippedRelease-60

The builder pass of 2026-12-27, node d. It ran no merge bar, no self-test and no gate leg but the naming lexicon. Both
criteria were seen by one case run by name, over a bare remote and its clones, with the landing pushed by this tree's own
lander and the review fired by its own driver.

**Evidences:** DEPL-dShippedRelease-60
- AC1 — `python deploy_fixture.py --case review-rewalk` — another name of `engine-two-runs-queue`. The placed review exits 3,
  `dispose-landing` files a clean report, and `--deploy run` then prints the field as it stands, reaches `deploy.close` and
  ends on `walked`. `read-landing` still reads `disposed`, and one line `"trigger": "owed"` was printed in all.
- AC2 — `--deploy review` — run twice in the same case before the disposal. The second run exits 3 on `pending · fired
  already` with the arguments of the first, and one `--trigger` was fired between them.

The other values of the field were read in `check_review_values`, in the world of `engine-walk`, over planted records:
`disposed`, `not-placed` and `pending` fire and write nothing, a value no item writes is refused, and a trigger that refuses
leaves the field as it was. With the first step cut out in memory, the checks of each value missed.

The record's new first value was read by `landing-written` and `core-routes`, and the walk of a landing nobody asked to
review by `engine-landed`.

The staged break of section 7 over the case itself is the main loop's at the close.
