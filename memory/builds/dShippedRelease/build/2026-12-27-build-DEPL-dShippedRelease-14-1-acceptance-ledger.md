# DEPL-dShippedRelease-14 — acceptance ledger

**Serves:** log DEPL-dShippedRelease-14
**Caused-by:** DEPL-dShippedRelease-14

The builder pass of 2026-12-27, node d, left no ledger. The main loop wrote this one from the logs of that pass's case
runs, each a run of the builder's over the committed code, and saw no criterion itself. It ran no merge bar, no self-test
and no gate leg. The criteria sit in the worlds of existing cases, and `CASE_NAMES` gives each its own name.

**Evidences:** DEPL-dShippedRelease-14
- AC1 — `python deploy_fixture.py --case review-not-placed` — another name of `engine-landed`. At the default the walk prints
  `not-placed · review.deploy=opt-in` for the record, the records landing and the close each print `not placed`, and
  the close passes. None of the three lines holds the word `clean`.
- AC2 — `python deploy_fixture.py --case review-owed` — another name of `engine-two-runs-queue`. With the landing on the
  remote, `--deploy review` exits 3 and `--deploy close` exits 3 on `held · check_landing_review · pending`. A planted
  `review: lgtm` holds it as an unreadable field, and a disposed one lets it pass.
- AC3 — `python deploy_fixture.py --case review-values` — another name of `engine-walk`. `owed` fires over a Tier-2 and a
  Tier-1 unit, `owed-above-tier` over the Tier-2 one alone, `off` and `opt-in` over neither, and a breakpoint placed before
  `item.deploy.notify` fires under `off`, its cause `placement`. The walk reaches it after `deploy.recommend`.
- AC4 — `python review_pin.py --landing <sha>` — read in `core-routes`: a `diff-review`, its base the first parent, no
  `preset`, `diff defaults · no Deploy lens`, and `Deploy` once a row names `landing`.
- AC5 — `python deploy_items.py dispose-landing <sha> <report>` — read in `core-routes`: two findings file two intakes, a
  second run files none, and a report with no `## Verdict` line exits 2 with the field as it was.
- AC6 — `python deploy_fixture.py --case review-clean` — another name of `engine-two-runs-queue`. The clean report reads
  `disposed · 0 finding(s)`, is on the default branch in the one landing that carries the transition, and the close passes.
- AC7 — `python deploy_fixture.py --case review-trigger-landed` — another name of `core-routes`. The real
  `unattended.sh --trigger fixture` exits 0 for the finished run's own `landing:<sha>`. The subject `closing`, another
  build's landing, a sha no record names, a record that does not read and a short sha each exit 1 with check 26.
