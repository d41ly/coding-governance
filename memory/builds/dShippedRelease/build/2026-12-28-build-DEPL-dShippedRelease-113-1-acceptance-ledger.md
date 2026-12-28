# DEPL-dShippedRelease-113 — acceptance ledger

**Serves:** log DEPL-dShippedRelease-113
**Caused-by:** DEPL-dShippedRelease-113

The builder pass of 2026-12-28, node d. It ran no merge bar, no self-test, no suite and no gate leg but the naming lexicon. The
criteria were seen by one case run alone, over a bare remote and its clones, `RUN_CLAIMS` on: `core-routes`, whose new other names
are `record-clean`, `record-clean-refused` and `record-clean-again`.

**Evidences:** DEPL-dShippedRelease-113
- AC1 — `python deploy_items.py record-clean <sha> <return.json>` — in `core-routes`, over the green landing, the return of a review
  that raised nothing exits 0. The record stands in the build's reviews folder, byte for byte as the spec's section 4 shows it, with
  `## Verdict: CLEAN`. `read-landing` on the other clone prints `disposed · 0 finding(s)` and that record's path.
- AC2 — `disposed · 0 finding(s)` — in that case a return whose one finding was refuted leaves a record that ends on its table, and the
  field reads so. The kit's own reader answers that row as `refuted`. The return's note was given a second line that says
  `## Verdict: BLOCKED`, and the record still states the one verdict.
- AC3 — `git status --porcelain` — in that case a return with a `report`, one with `pending` `["lens-a"]`, one that reads
  `deferred-platform` and one with no whole `round` each exit 2 on `record-clean — <sha8> · not a clean return · <key>`. A file that
  does not parse, an empty one and one that holds a list exit 2 too. The status and the landing record's ref are as they were.

**The rest of S4.** A landing whose record names no unit, one that names a path in a unit's place, one the pin refuses and one whose
disposal raises each exit 2, and no record stands after it.

**A second run.** Asked again, a landing disposed already is printed as it stands. A record left on an earlier day, with the field back
at `pending`, is the one disposed, and no second one is written. A return that says something else than that record does is refused by
the record's name.

**The plants.** Each return holds every key the review harness returns on its two paths with no report, by `render_clean_return`. The
fixture reads no key off the harness, so a renamed one is refused at the first real run.

**The failing side.** A scratch run with the admission answering yes to every return read MISSED on both checks of AC3 and on the check
of AC1. One with the disposal left out read MISSED on the checks of AC1 and AC2.

**A miss that did not come back.** The first whole run of `core-routes` read MISSED on a check of DEPL-dShippedRelease-13, `S3: a record of
another commit is refused`, which runs ahead of this unit's: the second clone had fetched the ref and answered that its commit was not
there. The same read repeated alone held each time, and the second whole run held on every check. Its cause was not found.

No case was added to the leg and no ceiling moved. The checks sit in `core-routes`, on a landing that case plants already, and nothing
was put into `engine-two-runs-queue`. No walk through the driver was added.

**Owed.** The legs of section 7, the legs `deploy items`, `docs` and `help page commands`, `check_roles.py`, and the RED and the green of the
`New arm:` line, all at the close.
