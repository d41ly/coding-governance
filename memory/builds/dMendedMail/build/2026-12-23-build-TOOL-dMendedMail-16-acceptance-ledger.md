# TOOL-dMendedMail-16 — acceptance ledger

**Serves:** journal TOOL-dMendedMail-16
**Caused-by:** TOOL-dMendedMail-16

This pass ran no merge bar and no self-test suite. Each new suite arm was cut out of its suite with the fixture it
reuses and run alone, so its run inside the suite is owed. Every mutation named below was made in a scratch copy.

**Evidences:** TOOL-dMendedMail-16
- AC1 — the lap block cut out with its `run_ih` fixture and run alone — printed no `FAIL` over 19 assertions, 14 of
  them the older ones: the ENVIRONMENT flake left a fact of count 1 beside its `hold · inherited-red` line, and the
  INHERITED red printed `laps  none` and left no fact. With the lap written for `other` alone, both of those failed.
- AC2 — `python tools/run-gates/verdict_flow.py --fixture laps` — exited 0 over the older cases and the new ones. It
  went red with each source of the grader dropped, the base left unmoved, R compared in place of the merged commit,
  the restarts unbounded, and the comparison off by one. After the pass commit it gained the case of a file moved out
  of the script's directory, red before that fix. At the merge it exited 1 where the kit and the temp directory are on
  two Windows drives, `ValueError` from `derive_manifest_rel`. That was reproduced here with the temp directory on C:
  and the kit on D:, and with the fix it exits 0 there and with both on D:.
- AC3 — the first probe of section 4 "The two probes" — printed `tools/loop/budget.py`, an empty line, then
  `.lexicon.conf`. The `grep -c` printed 0 for the runner and 1 for the library.
- AC4 — the second probe of section 4 "The two probes" — printed `1 1 1 1 1`. The `grep -n` named line 2357, in the
  paragraph that opens "Contention draws nothing" at line 2351.
- AC5 — `python tools/loop/termination.py --fixture --plant <case>`, once per plant of section 4 "The plants" — each
  of the eleven exited 0 and printed `held`. `limit-comment-only` was red on the old search first, and each other
  plant went red with its own branch of the rule dropped.
- AC6 — `python tools/loop/termination.py check` — exited 0 with `0 finding(s)` before this commit. The composition is
  read at HEAD, so it is run again after it, and that reading is in the pass's return.
- AC7 — the new loop of `tools/run-gates/run-gates.gov.test.sh`, cut out and run alone — ran the 17 names of `FIXTURES`
  and set no failure. In a scratch clone with `n <= int(value)` changed to `n < int(value)` it named the fixture
  `laps` and set the failure.
- AC8 — the in-place arm cut out with its `init_declared_merge` fixture and run alone — printed no `FAIL` over 6
  assertions: under `full` no `barenv.txt` was left and the output named `laps  4 of 3`, and under `covered` it held
  no `laps  ` line. It went red with the in-place call deleted, and with the `covered` guard dropped.

Every leg section 7 names is OWED to the main loop, but `lexicon naming predicates`, whose staged grading ran in this
pass and passed. `run-gates canary` is the only observer of the moved comparator inside a bar.
