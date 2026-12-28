# DEPL-dShippedRelease-84 — acceptance ledger

**Serves:** log DEPL-dShippedRelease-84
**Caused-by:** DEPL-dShippedRelease-84

The builder pass of 2026-12-28, node d. It ran no merge bar, no self-test, no suite and no gate leg but the naming lexicon. AC1 and
AC2 were seen by one case run alone, over a bare remote and its clones, `RUN_CLAIMS` on, under a landed `review.deploy = "owed"`
and past the build's own leases. The two case names below are other names of `core-routes`.

**Evidences:** DEPL-dShippedRelease-84
- AC1 — `python deploy_fixture.py --case review-forged-verdict` — a report in the build's own `reviews` folder on the default
  branch says `## Verdict: fine`, and another holds `## Verdict: CLEAN` twice. With each named in the field, the close exits 3 on
  `held · check_landing_review · forged · verdict`.
- AC2 — `--case review-forged-blocked` — a report says `## Verdict: BLOCKED` beside `disposed · 0 finding(s) · ` and its path. The
  close exits 3 on the same line. Beside a count of one finding `check_review_field` lets the same report by.
- AC3 — `REPORT_VERDICTS` — read by the case that `python deploy_items.py --selftest` gains, run by itself. Over this tree it
  passes. Over a scratch copy of the kits whose hygiene script respells `CLEAN`, the one case fails, exit 1, and names
  `REPORT_VERDICTS` with both sets. With that script gone it prints `not graded · no memory-tree kit`. The whole self-test is
  owed: the hook refuses it to this role.

The closes were asked of `deploy_items.py close` in the case's own process, which is what the driver's `--deploy close` runs.

`engine-walk` reads the pure parts in its own process: each spelling of the verdict line, the compare over this tree and over
scratch copies that respell a verdict, add one and hold no compare, and the endings of a report's name. The leg `deploy items`
runs that case, so the compare is asked on every bar. No leg runs `deploy_items.py --selftest`.

`dispose-landing` refuses the same verdicts before it files anything. That was read off `parse_confirmed_findings`, the parse the
verb files by, and one report with no verdict line went through the verb itself.

In a scratch copy the reader took the first line whatever it said and the BLOCKED rule was cut out. The three closes above then
let the build by, and the read of `parse_confirmed_findings` missed too. With the compare cut out, the changed copies of the
hygiene script were no longer refused.

`core-routes` gained three closes and took about a fifth longer. No case was added to the leg and no ceiling moved.

**Owed.** The leg `deploy items`, `deploy_items.py --selftest`, and the RED and the green of both `New arm:` lines of section 7,
all at the close.
