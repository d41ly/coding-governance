# DEPL-dShippedRelease-136 — acceptance ledger

**Serves:** log DEPL-dShippedRelease-136
**Caused-by:** DEPL-dShippedRelease-136

The builder pass of 2026-12-28, node d. It ran no merge bar, no self-test, no suite and no gate leg but the naming lexicon. Each
criterion was seen in the case `engine-walk`, whose other name is `review-no-confirmed-row`, over a bare remote and its clones with
`RUN_CLAIMS` on.

**Evidences:** DEPL-dShippedRelease-136
- AC1 — `table holds no row` — `dispose-landing` over a `CLEAN WITH FIXES` report whose table has a head and no finding, and no shape
  line, exits 2 on that line. The landing record reads `review pending` as before and no request is filed. A `CLEAN` report with the
  same table ends the same way.
- AC2 — `no confirmed row` — a `CLEAN WITH FIXES` report that lists one refuted finding alone exits 2 on
  `no confirmed row under CLEAN WITH FIXES`, the field and the requests as they were.
- AC3 — `disposed · 0 finding(s)` — a `CLEAN` report over that refuted finding is disposed so, exit 0, and `read-landing` prints that
  field with the report's path.

**The two askers.** `check_table_rule` reads each table once and puts it to both under all three verdicts, in the case's own process:
no table, one that reads, a malformed one, one with no row, one with nothing confirmed and one with a row nobody judged. A walk of
each asker stands beside it: `dispose-landing` in the criteria above, and a close over a field set by hand to the first report of AC1,
which prints `forged · count`.

**The real reports.** The rule was run over every review record under `memory/builds/` in its own process. It refuses none of them:
each table there has a row, and each table under `CLEAN WITH FIXES` or `BLOCKED` has a confirmed one. The records that
`derive_confirmed_rows` does refuse are refused by DEPL-dShippedRelease-115's rule, for having no table.

**The ask DEPL-dShippedRelease-165.** `check_record_reads` gives the landing record and the core verdict a `git log` that fails once
and then answers, and one that fails twice. The first reads. The second is a dead probe that says
`does not read: git log exited 128, fatal: planted 2`. A commit that the caller names and the clone lacks is asked for once, over git
as it is, and its line holds git's own `bad object`.

**The failing side.** The new checks were given each of five wrong programs. The rule of DEPL-dShippedRelease-115 alone disposed all
three reports of AC1 and AC2 at no finding and let the close by. With only the arm of S2 cut out, AC2 missed. With that arm asked of
`CLEAN` too, AC3 missed. A reader that tries once missed on the read that fails once, and one that tries a named commit twice missed
on the last check.

No case was added to the leg, no ceiling moved, and nothing was put into `engine-two-runs-queue` or `core-routes`. In
`core-routes` the words that one check expects moved with the line.
Each case ran beside other runs of this pass, on a machine another session shares.
`engine-walk` held in 256 s (PINNED, node d, 2026-12-28). What it gains took 35 s of a run alone (PINNED, node d, 2026-12-28).
`core-routes` held in 402 s (PINNED, node d, 2026-12-28).
The cases that read a landing record or a core verdict in another way held too: `landing-forged`, `landing-takeover`, `landing-carries`,
`core-record`, `core-undeclared`, `core-settled-filed` and `distill-unarmed`.

**Owed.** The legs of section 7, the legs `deploy items`, `docs` and `help page commands`, `check_roles.py`, and the RED and the green
of the `New arm:` line, all at the close.
