# DEPL-dShippedRelease-115 — acceptance ledger

**Serves:** log DEPL-dShippedRelease-115
**Caused-by:** DEPL-dShippedRelease-115

The builder pass of 2026-12-28, node d. It ran no merge bar, no self-test, no suite and no gate leg but the naming lexicon. The
criteria were seen by one case run alone, over a bare remote and its clones, `RUN_CLAIMS` on: `core-routes`, whose new other name is
`review-no-appendix`.

**Evidences:** DEPL-dShippedRelease-115
- AC1 — `python deploy_items.py dispose-landing <sha> <report>` — over a `CLEAN WITH FIXES` report of two confirmed rows whose
  appendix goes by another heading it exits 2 on `dispose — <sha8> · no appendix under CLEAN WITH FIXES`. No request is filed,
  `review` still reads `unfired` and the report stays as it was staged.
- AC2 — `confirmed=-` — a `CLEAN` report with no table is refused, exit 2, under a line of `confirmed=2` and under one of
  `confirmed=-`, each on `no appendix under CLEAN`. One whose table has no `verdict` column is refused too, exit 2, on the column's name.
- AC3 — `disposed · 0 finding(s)` — is what the landing record holds after a `CLEAN` report with no table and no line of the
  harness's, and after one whose line reads `confirmed=0`. The clean record that DEPL-dShippedRelease-113 writes passes in that
  same case as before.
- AC4 — `python deploy_fixture.py --case review-no-appendix` — a field of no finding, set by hand to a report of AC1's shape on the
  default branch, exits 3 on `held · check_landing_review · forged · count`.

**One rule, two askers.** `check_report_table` is asked by `derive_confirmed_rows` ahead of any row, and the close and the disposal both
read the rows there. The case grades a table of reports in its own process: no table, one that reads and one that is malformed, under
each verdict and each count the harness's line can state. Both sides answer each alike.

**What stood.** The disposal refused a report with no table beside a verdict that is not `CLEAN` already, in a sentence of its own.
The close let that report by, and neither side read the harness's line where there was no table.

**The reports this tree holds.** No tracked review record states `CLEAN` over no table beside a line that counts a finding, so the half of
the rule that reads the line refuses none of them. The older records that hold no table beside another verdict would each be refused, as
the disposal refused them before. The remote holds no landing record, so no field names one of them.

**The failing side.** A scratch run of that case with the missing-table half of the rule cut out read MISSED on the check of AC1 and on
those of AC2 that list nothing: `dispose-landing` wrote a disposal of no finding for each. The table of reports missed too, and so did the
older checks that read the field after such a disposal or grade a report that lost its table. The run left out the parts of the case
that read no table.

No case was added to the leg and no ceiling moved. Nothing was put into `engine-two-runs-queue`, and no walk through the driver was
added.

**Owed.** The legs of section 7, the legs `deploy items`, `docs` and `help page commands`, `check_roles.py`, and the RED and the green of
the `New arm:` line, all at the close.
