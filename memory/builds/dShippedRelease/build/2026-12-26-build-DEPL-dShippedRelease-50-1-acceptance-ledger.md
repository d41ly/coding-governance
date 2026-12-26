# DEPL-dShippedRelease-50 — acceptance ledger

**Serves:** log DEPL-dShippedRelease-50
**Caused-by:** DEPL-dShippedRelease-50

The builder pass of 2026-12-26, node d. It ran no merge bar, no self-test and no gate leg but the naming lexicon. Each
line below was seen through `deploy_items.py --fixture --plant <case>`, a bare remote and two clones.

**Evidences:** DEPL-dShippedRelease-50
- AC1 — `parent-spec-run-landed` — the run record in LANDING and the README DEFERRED: `held`, exit 3;
  `parent-rotated-then-building`, a rotated run record beside a live one in BUILDING: `held`, exit 3.
- AC2 — `parent-deferred` — the run record in ABORTED beside a README reading DEFERRED: `withdrawn`, exit 4;
  `parent-incomplete`, an abort halted `budget-exhausted`: `withdrawn`, exit 4, and `held` with the `ABORTED` test
  taken out; `parent-moved-deferred`, a recorded move to deferred: `withdrawn`, exit 4.
- AC3 — `spec run` — `spec-run-landing`, every unit row of `fixture` DEFERRED beside a parent reading `held`: exit 0
  with no policy file and under each value of `deps.landing`; `spec-run-one-closed`, one row CLOSED: exit 3 and
  `awaiting`. With the exemption forced off the first exits 3, and with it asking for any DEFERRED row the second
  exits 0.

`read_build_rows` answers one status per unit row over every build README of this tree, and names a `CLOSED` row
exactly where the pattern it replaces did. A README with no unit row, and one HEAD does not hold, are no spec run, and
a status changed in the working tree alone moves no answer.

**The arm.** The `New arm:` line is written and OWED its red and its green: `deploy_items.py --selftest`, whose staged
break is a build status of DEFERRED tested as `withdrawn`.
