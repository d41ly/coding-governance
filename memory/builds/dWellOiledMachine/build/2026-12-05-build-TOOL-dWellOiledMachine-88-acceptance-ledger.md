# TOOL-dWellOiledMachine-88 — acceptance ledger

**Serves:** journal TOOL-dWellOiledMachine-88
**Caused-by:** TOOL-dWellOiledMachine-88

No merge bar, no self-test suite and no gate leg ran in this pass, the naming lexicon excepted (`lexicon OK`).
The criteria were observed on 2026-12-05 at base `479d859bd` by a `python -c` probe of
`check_pruned_head` in `tools/runlog/record.py`, the predicate `runlog.py verify` routes a differing
commitment through, over a scratch journal directory whose run start was t=1000. The section 7 `New arm:`
line was written, not run: `test_record_pruned_head` in `tools/runlog/selftest.py`, holding the
`foreign-producer` and `unparseable-head` cases; its RED-first observation, the `verify` CLI's own output for
AC1 and AC2, and the legs section 7 lists are owed to the main loop at the close.

**Evidences:** TOOL-dWellOiledMachine-88
- AC1 — a `runtime.log` whose one line is at t=10, before the start, beside a `driver.log` whose first
  parseable line is at t=2000, returned the `pruned` why opening `the journal's oldest line
  (1970-01-01T00:33:20Z) is newer than this run's start` and ending `; gates empty; pushes empty`: the
  producer outside `mdl.JOURNALS` decided nothing. A `pushes.log` whose head precedes the start returned None,
  the `mismatch` branch, so a producer inside the population still decides. Owed: the `foreign-producer`
  case's `verify` exit 0.
- AC2 — a `driver.log` opening with a line with no `t` and a line that does not decode, then lines at t=2000
  and t=2100, returned the same `pruned` why naming 00:33:20Z, the first parseable line's instant; a
  `driver.log` of unparseable lines only, beside a `gates.log` holding one unparseable line and no
  `pushes.log`, returned the why opening `every producer file
  is empty` and ending `; driver empty; gates empty; pushes empty`; a `driver.log` whose first parseable
  line, after an unparseable one, precedes the start returned None. Owed: the `unparseable-head` case's
  `verify` exit 0.
- AC3 — `grep -n "S1 and S2 supersede spec 72's S1"` over the spec printed line 59, S3's supersession line;
  `git diff --cached --name-only | grep -c TOOL-dWellOiledMachine-72` over the pass's staged set printed `0`.
  Owed: the same count over `479d859bd..HEAD` once committed.
