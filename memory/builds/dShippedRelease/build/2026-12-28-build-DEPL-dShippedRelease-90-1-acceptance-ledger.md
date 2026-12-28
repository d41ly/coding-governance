# DEPL-dShippedRelease-90 — acceptance ledger

**Serves:** log DEPL-dShippedRelease-90
**Caused-by:** DEPL-dShippedRelease-90

The builder pass of 2026-12-28, node d. It ran no merge bar, no self-test, no suite and no gate leg but the naming lexicon. The
criteria were seen by two cases, over a bare remote and its clones, `RUN_CLAIMS` on, under a landed `review.deploy = "owed"`:
`core-routes`, whose other name is `review-forged-old-report`, and `engine-two-runs-queue`, whose other name is `review-clean`.

**Evidences:** DEPL-dShippedRelease-90
- AC1 — `python deploy_fixture.py --case review-forged-old-report` — the report and the field that `dispose-landing` wrote for one
  landing of the build are put on the record of another. The report stands on the default branch, and its path, verdict and count
  hold. The close exits 3 on `held · check_landing_review · forged · landing`. In `review-clean` the report of the spec run's
  landing, which came earlier, is read for a later landing of the build, and gets that answer too.
- AC2 — `python deploy_items.py dispose-landing <sha> <report>` — a report that states the range of the landing before this one is
  refused, exit 2, with nothing filed and `review` as it was. The second half is not built as written, by the first deviation
  record of this pass: the verb writes no line, so a report that states no range, or two, is refused the same way. Over an honest
  report two runs leave its bytes as they were.
- AC3 — `--case review-clean` — a report that states the range the driver pinned, each end cut to eight digits, goes through
  `dispose-landing` and the records landing of `--deploy unlease`. The walk run again then ends with `deploy.close` passed and no
  `forged` line.

`check_range_reads` asks the term about one landing on two nodes, over histories planted in the case's own clone, with the outcome
read handed to it. On neither node does an honest report read as another landing's. The two answers differ where the report starts
past the tip that a node derives: that node cannot tell it from a start inside the landing, and says `unpinned`.

Staged breaks of the term, each alone, turned those reads red: the compare cut out, the start not compared, an honest report
called forged on the second node, the wider range refused on the first, and the whole text read in place of the opening.

No case was added to the leg and no ceiling moved. `core-routes` gained one close and the refused disposals, and
`engine-two-runs-queue` one commit on the default branch and one read.

**Owed.** The leg `deploy items`, and the RED and the green of section 7's `New arm:` line, all at the close.
