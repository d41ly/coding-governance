# TOOL-dWellOiledMachine-72 — acceptance ledger

**Serves:** journal TOOL-dWellOiledMachine-72
**Caused-by:** TOOL-dWellOiledMachine-72

No merge bar, no self-test suite and no gate leg ran in this pass, the naming lexicon's `--suggest` excepted
(OK for `check_pruned_head` and `test_record_pruned_verify`). The criteria were observed on 2026-12-05 at base
`0a7a90190` by `python tools/runlog/runlog.py verify` run in this worktree over the committed record
`memory/builds/aCarriedStop/build/2026-11-13-build-TOOL-aCarriedStop-1-runlog-17926918.md`, against scratch
copies of this clone's journal directory, with `RUNLOG_STATE_DIR` in the run's scratch. The section 7 `New arm:`
line, `test_record_pruned_verify` in `tools/runlog/selftest.py`, was written, not run: its RED-first observation
and the legs section 7 lists are owed to the main loop at the close.

**Evidences:** TOOL-dWellOiledMachine-72
- AC1 — the untouched copy verified `match — 416 journal line(s)`, exit 0; each producer file of the copy cut by the runtime kit's `write_retained_lines` at 2026-12-01T00:00:00Z, after the run's last line, then verified `pruned — the journal's oldest line (2026-12-01T00:11:34Z) is newer than this run's start (2026-11-13T11:19:21Z), so retention removed the lines its commitment hashed`, exit 0:
  the base's own `runlog.py`, extracted by `git archive HEAD`, read the same cut copy as `mismatch`,
  exit 1, which is the red. The live `driver.log` holds one NUL-padded unparseable line the prune
  keeps, which became the cut file's first line and read `mismatch`, as section 5 states for a file
  with no head; the probe dropped that line, the head reading being TOOL-dWellOiledMachine-88's.
- AC2 — a fresh copy keeping every line, one hashed `rc=0` byte of an aCarriedStop line in `driver.log` edited to `rc=7`, verified `mismatch`, exit 1, never `pruned`.
  A cut copy whose `gates.log` was then emptied verified `mismatch`, exit 1: an empty file has no head.
- AC3 — `grep -n "cannot tell retention" tools/runlog/record.py tools/runlog/README.md` named the limit in both, `tools/runlog/record.py#check_commitment` and `README.md:597`.
  Spec 16's revision-log line is NOT written: scratch-guard refuses the builder role a write to spec
  16 beyond its status cells, so S4's rev-7 line naming this unit and finding 49 is handed back to the
  spec-writer role, and this half of AC3 is owed.
