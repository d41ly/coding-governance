# TOOL-aTetheredBrood-22 — acceptance ledger

**Serves:** journal TOOL-aTetheredBrood-22
**Caused-by:** TOOL-aTetheredBrood-22

No merge bar, no self-test suite, no selftest arm and no gate leg ran in this pass. Every observation
is a scratch probe on node a, 2026-11-27, from base `b1e6d382`: a `python -B` script under the run's
scratchpad that copies `owner.py` with one cut into a scratch folder, imports it ahead of the kit, and
makes the arm's staged call with the arm's three stubs, without importing `selftest`; and the spec's
two AC3 greps as written. Nothing was started or ended by a probe.
OWED AT THE CLOSE, by the main loop: AC1 and AC2 through the spec's `broken` call, which runs the arm
and its live half, the census selftest, and the `New arm:` line's RED-first.

**Evidences:** TOOL-aTetheredBrood-22
- AC1 — owed to the main loop — the staged probe over the landed file printed `(False, 'unread', 'windows')`, the arm's want.
- AC2 — owed to the main loop — the staged probe over the guard, moved and narrow copies printed `(False, None, 'windows')`, `(True, 'unread', 'windows')` and `(False, 'unread', 'unread')`, each its cut's row red; each cut stood once in the file.
- AC3 — the spec's greps — the first printed docstring lines 24 and 27 of `owner.py` and 40 and 41 of `leak_shapes.py`; the second printed 0 for each file.
- AC1, AC2 — the main loop at the close, `c12d3be76` — the spec's `broken` call in a kill-on-close job: `none` printed `owner from the copy` and `ok`, exit 0; `guard`, `moved` and `narrow` each printed `owner from the copy` and a FAIL whose third element is `(False, None, 'windows')`, `(True, 'unread', 'windows')` and `(False, 'unread', 'unread')`, exit 1. The census selftest ran whole, 113 passed and 0 failed.
- seen-red — `process-monitor census selftest` — red `c12d3be76` — green `c12d3be76` — the staged half of `test_an_ended_row_has_no_verdict` over three copies of `owner.py`, the guard, the moved-start disjunct and the narrowed branch each cut: each FAILs on its row
