# DEPL-dShippedRelease-130 — acceptance ledger

**Serves:** log DEPL-dShippedRelease-130
**Caused-by:** DEPL-dShippedRelease-130

The builder pass of 2026-12-28, node d. It ran no merge bar, no self-test, no suite and no gate leg but the naming lexicon. The
criteria were seen by one case run alone, over a bare remote and its clones, `RUN_CLAIMS` on: `engine-walk`, whose new other name is
`review-reason-record`, over a landing of its own.

**Evidences:** DEPL-dShippedRelease-130
- AC1 — `python deploy_items.py dispose-with-reason <sha> --reason 'a | b'` — over a landing that reads `pending` it exits 0. The record
  opens `**Serves:** diff-review` and stands byte for byte as the spec's section 4 shows it. `read-landing` on the other clone prints
  `disposed · 1 finding(s)` and that record's path. The real intake filed one request more, `landing-review <sha> 1`; no stub stands there.
- AC2 — `python tools/workflows/review_replay.py --facts <that record>` — asked by the loop kit's own door, `read_report_facts`, it
  answers `table` `ok`, `kind` `diff-review`, the landing's `range` and one row, whose `verdict` is `confirmed` and whose `reason` is
  `a | b`.
- AC3 — `python deploy_fixture.py --case review-reason-record` — the program of the records landing commits that record with the build's
  transition, git pushes both, and `--deploy close`, asked through the driver, prints `close — fixture · closed` and no `forged`. Ahead of
  that a second run of the verb, with another reason, prints the field and leaves the tree, the ref and the requests as they were.
- AC4 — `python deploy_items.py --selftest` — its two new cases were run alone, by `--fixture --plant`. `table-one-writer` prints that the
  heading is spelled in `write_reason_record`, exit 0. `table-second-reader`, over a planted function that compares a line with it, exits
  1 and names that function, and so does `table-one-writer` run in a scratch copy of the kit with a reader added. The run of `--selftest`
  itself is owed at the close.

**What a reason can hold.** A bar, a row of bars, a line break of each kind, a backtick and a fence, a heading line, a `## Verdict:` line
and a last backslash with a bar were each given to the verb, and each record was read by the kit's own reader. Each leaves one row, one
verdict and as many lines as a plain reason.

**With no base.** `render_landing_record` and `write_reason_record` write the same report without its range line. On HEAD
`test_report_names_landing` admits no such report, so the verb says why the pin refused and writes nothing, exit 2. The admission is
DEPL-dShippedRelease-131's, and once that function answers yes the verb goes through, as a check of the case shows with its answer planted.

**The clean record.** `core-routes`, which holds `record-clean` to its bytes, was run alone after the change and held on every check.

**The failing side.** A scratch run with the appendix cut from `body` read MISSED on the checks of AC1, AC2 and AC3. One whose reason was
written unfolded was refused by the reader at `a | b`, and the case raised. One that let a report with no range by read MISSED on the
check of a pin that refuses.

No case was added to the leg and no ceiling moved. The case ran alone, after the change, in 140 s (PINNED, node d, 2026-12-28).
The new check over a world of its own took 34 s (PINNED, node d, 2026-12-28). Nothing was put into `engine-two-runs-queue` or
`core-routes`, and no walk through the driver was added.

**Owed.** The legs of section 7, the legs `deploy items`, `docs` and `help page commands`, `check_roles.py`, and the RED and the green of
both `New arm:` lines, all at the close.
