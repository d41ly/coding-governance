# TOOL-dMendedMail-15 — acceptance ledger

**Serves:** journal TOOL-dMendedMail-15
**Caused-by:** TOOL-dMendedMail-15

This pass ran no merge bar and no self-test suite. AC1 reads the composition at HEAD, so before this commit it was
read in a scratch clone of the branch whose tip held the same working tree. Each new suite arm was cut out of its
suite with the fixture it reuses and run alone, so its run inside the suite is owed.

**Evidences:** TOOL-dMendedMail-15
- AC1 — the `python -c` command of section 6, in the scratch clone — printed `[] []`. With `limits` dropped from the
  verdict row it printed the merge cycle, with `limits` dropped from the flakes row both flakes cycles, and with
  `waits` dropped from the route row the route item cycling on itself, each beside its `counted` finding.
- AC2 — `python tools/loop/termination.py --fixture --plant limit-declared`, then `--plant limit-unread` — each
  printed `held` and exited 0. With the set-aside taken on the mark alone, the second printed `MISSED` and exited 1.
- AC3 — the two `python -c` commands of section 6 — printed the values of section 4 for the three rows, each line
  ending `False`, and `route-back fix-pass review-round re-dispatch research`.
- AC4 — `python tools/run-gates/verdict_flow.py --fixture contended-pair` — exited 0 and printed `owner  slow leg
  contended, no quiet host within 72 h` at 73 hours and `awaiting quiet host  slow leg` at 71. The `grep -c` printed `1`.
- AC5 — the script of section 4 "The lander probe" — printed the `attempt 1/3`, `attempt 2/3` and `attempt 3/3` lines,
  `moving faster than the gate (3 attempts exhausted)`, then `exit 1`, in 15 s (PINNED, node d, 2026-12-23).
- AC6 — `python tools/run-gates/verdict_flow.py --fixture laps` — exited 0 over the planted cases. It went red with
  the tree hash as the state, with the comparison off by one, and with records commits counted as product.
- AC7 — the sliced `check_gate_laps` over a doubled `laps` — exit 3 gave return 1, one ask and `DOD_OUT` naming
  `slow leg` and `flow.route-backs`; exit 2 gave return 1 and no ask; exit 0 gave return 0. With exit 3 admitted it
  returned 0 and filed nothing. The `grep -n` lists the call at 16590 and the runner's start at 16599.
- AC8 — the three `grep -c` commands of section 6 — printed 3 and 2 for `on-limit`, 1 and 1 for `gate-laps`, and 1
  for `verdict_flow.py laps`.

The new arm of `tools/push-main.test.sh`, row 20b, passed alone, and failed with the attempt count left unmoved after
a race: the stub stops racing after six gates, and that lander landed on the seventh. The new block of
`tools/unattended/unattended.test.sh` passed alone at 14 assertions, and four of its close assertions failed with
the driver's two calls removed. That fixture's build names no roster family, so the whole close files no ask there;
the ask is observed on the sliced function alone.

In the scratch clone `python tools/loop/termination.py check` still reported seven stale pending rows, four of them
this unit's cycles: TOOL-dMendedMail-6 deletes them. Every leg section 7 names is OWED to the main loop, but `lexicon
naming predicates`, which ran in this pass and passed.
