# TOOL-dWellOiledMachine-86 — acceptance ledger

**Serves:** journal TOOL-dWellOiledMachine-86
**Caused-by:** TOOL-dWellOiledMachine-86

No merge bar, no self-test suite and no gate leg ran in this pass, the naming lexicon excepted (`lexicon OK`).
The criteria were observed on 2026-12-05 at base `a3de1d571` by a `python -c` probe of
`check_pruned_head` in `tools/runlog/record.py`, the predicate `runlog.py verify` routes a differing
commitment through, over a scratch journal directory. The section 7 `New arm:` line was written, not run:
`test_record_pruned_idle_producer` in `tools/runlog/selftest.py`, holding the `idle-producer` and `all-empty`
cases; its RED-first observation, the `verify` CLI's own output for AC1 and AC2, and the legs section 7
lists are owed to the main loop at the close.

**Evidences:** TOOL-dWellOiledMachine-86
- AC1 — a `driver.log` whose one line is ten minutes after the start, beside an empty `pushes.log` and no
  `gates.log`, returned the `pruned` why opening `the journal's oldest line (2026-09-13T10:10:00Z) is newer
  than this run's start` and ending `; gates empty; pushes empty`; an absent `pushes.log` returned the same.
  Owed: the `idle-producer` case's `verify` exit 0.
- AC2 — a `driver.log` whose first line precedes the start, beside the empty `pushes.log`, returned None, the
  `mismatch` branch; with every file empty or absent the why opened `every producer file is empty`. Owed: the
  `idle-producer` edit's `verify` exit 1 and the `all-empty` case's exit 0.
- AC3 — `grep -n "S1 supersedes spec 72's §5"` over the spec printed line 44, S3's supersession line; `git diff
  --cached --name-only | grep -c TOOL-dWellOiledMachine-72` over the pass's staged set printed `0`. Owed: the
  same count over `a3de1d571..HEAD` once committed.
