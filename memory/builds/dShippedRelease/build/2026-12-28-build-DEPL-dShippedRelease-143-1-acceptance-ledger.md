# DEPL-dShippedRelease-143 — acceptance ledger

**Serves:** log DEPL-dShippedRelease-143
**Caused-by:** DEPL-dShippedRelease-143

The builder pass of 2026-12-28, node d. It ran no merge bar, no self-test, no suite and no gate leg but the naming lexicon. The
new arm of `review_replay.py` and the two of DEPL-dShippedRelease-137 beside it were cut out of their runner and called alone.

**Evidences:** DEPL-dShippedRelease-143
- AC1 — `--facts` — over a table of a head and two confirmed rows with no separator line it prints `table` `malformed`, the reason
  `the appendix has no separator line` and no row, and exits 0. With that line back it prints `ok` and both rows.
- AC2 — `dispose-landing` — in the case `engine-walk`, a report of two confirmed findings whose separator line is gone exits 2 on that
  reason. The landing record reads `review pending` as before, and no request is filed.
- AC3 — `--known` — the plant as the known record exits 2 on `REFUSED known` and the same reason, and as the `--candidate` on
  `REFUSED candidate`.
- AC4 — `read_appendix_table` — a walk of `git ls-files 'memory/**/reviews/*.md'` read 470 tables (PINNED, node d, 2026-12-28), and
  none reads `malformed`, for this reason or another.

**The real reports.** `read_appendix_table`, `parse_appendix_rows` and `parse_record_findings` were run over every one of those files,
once with the reader of 0c9509998a and once with this one. No answer moved, so there is no report to name.

**The inline fixtures.** Each appendix that `review_replay.py` and `replay_scorer.py` spell in their arms has a separator under its head,
read by eye. The tables of `check_count_reads` in `deploy_fixture.py`, called with no landing, answer as before.

**The failing side.** With the test taken out, `dispose-landing` disposes the report of AC2 at one finding, exit 0, and the other is not
filed, so its check misses. The arm `separator-absent` misses then too. It also misses where a line with no cell passes, where one
cell of dashes is enough, where a cell only has to open on a dash, and where an aligned separator is refused.

**What is not seen.** A last row that lost both its edge bars reads as a sentence that holds bars, and is left out. The docstring of
`read_appendix_table` says so.

No case was added to the leg and no ceiling moved. AC2 is one more walk in the world of `engine-walk`. That case
held in 177 s (PINNED, node d, 2026-12-28). Nothing was put into `engine-two-runs-queue` or `core-routes`.

**Owed.** The legs of section 7, the legs `deploy items`, `docs` and `help page commands`, `check_roles.py`, and the RED and the green
of the two `New arm:` lines, all at the close.
