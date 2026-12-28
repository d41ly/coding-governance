# DEPL-dShippedRelease-137 — acceptance ledger

**Serves:** log DEPL-dShippedRelease-137
**Caused-by:** DEPL-dShippedRelease-137

The builder pass of 2026-12-28, node d. It ran no merge bar, no self-test, no suite and no gate leg but the naming lexicon. The
two arms of `review_replay.py` were cut out of their runner and called alone.

**Evidences:** DEPL-dShippedRelease-137
- AC1 — `--facts` — over a table with a blank line between two rows it prints `table` `malformed` and
  `line 9 is a row below the end of the table`, and over one whose second row lost a cell, `malformed` and
  `row 2 holds 3 cells against 4 columns`. Both exit 0 with no row.
- AC2 — `dispose-landing` — in the case `engine-walk`, whose other name is `review-row-unplaced`, a report of two confirmed findings
  with either damage exits 2 on that reason. The landing record reads `review pending` as before, and no request is filed.
- AC3 — `--known` — either plant as the known record exits 2 on `REFUSED known` and the same reason. As the candidate, the
  first exits 2 on `REFUSED candidate`.

**What was left of S1.** DEPL-dShippedRelease-116 moved the cell-count refusal into `read_appendix_table` with the loop, so S1 is its
arm alone.

**The real reports.** `read_appendix_table` and `parse_record_findings` were run over every file under `memory/builds/*/reviews/`,
once with the reader of c731c43996 and once with this one. No answer moved, so there is no report to name.
None of them holds a bar below its table.

**The failing side.** With the reader of c731c43996 the first plant of AC2 is disposed at one finding, exit 0, and the second finding is
not filed. The arm `facts-row-unplaced` misses on it too, and so does `replay-row-unplaced`. Each arm also misses with the cell-count
refusal taken out, with a line that only opens on a bar taken for a row, and with a head alone read as no table. With any line
that holds a bar taken for a row, `facts-row-unplaced` misses on a sentence that quotes one.

No case was added to the leg and no ceiling moved. The two walks of AC2 took 5 s together (PINNED, node d, 2026-12-28), and
`engine-walk` held in 140 s (PINNED, node d, 2026-12-28). `check_count_reads`, which `core-routes` runs, has one entry changed and
none added.

**Owed.** The legs of section 7, the legs `deploy items`, `docs` and `help page commands`, `check_roles.py`, and the RED and the green
of the two `New arm:` lines, all at the close.
