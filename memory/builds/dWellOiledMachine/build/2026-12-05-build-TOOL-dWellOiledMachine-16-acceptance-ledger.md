# TOOL-dWellOiledMachine-16 — acceptance ledger

**Serves:** journal TOOL-dWellOiledMachine-16
**Caused-by:** TOOL-dWellOiledMachine-16

No merge bar, no self-test suite and no gate leg ran in this pass, the naming lexicon's own run
excepted. The criteria were observed on 2026-12-05 at base `54b9d4cdc` by the unit's own CLIs and
probe scripts over scratch git repositories under `%TEMP%`, each with the runtime and policy kits of
this tree on its kit path. The three `New arm:` lines of spec section 7 were written, not run: their
RED-first observations and the legs section 7 lists are owed to the main loop at the close.

**Evidences:** TOOL-dWellOiledMachine-16
- AC1 — `python journal.py write stall act=act-0123456789ab why=x`, run in a scratch repository, exited
  0, and the last line of `runtime.log` under its git common dir passed `check_line` and parsed to
  `p=runtime`, `ev=once`, `class=stall` and `act=act-0123456789ab`.
- AC2 — `journal.py write bogus act=x` and `journal.py write stall why=x` each exited 2, the first naming `JOURNAL_CLASSES` and the second `act or session`, and `runtime.log` was unchanged:
  the first printed that the class 'bogus' is outside JOURNAL_CLASSES, the second that a runtime line
  carries act or session and this one carries neither, and the file was byte-identical before and after.
- AC3 — `journal.py prune --now <T>` with T = 1800000000 over a `runtime.log` holding a line at 59 days
  before T, one at 61 days and a torn line whose `t` is no epoch: under a committed `runtime.journal = 60` it
  printed `journal — pruned · runtime.log · 1 of 3 line(s)` and kept the 59-day and torn lines; under
  `runtime.journal = "all"` it printed `journal — kept · runtime.journal is all, so nothing is pruned`
  and all three stayed.
- AC4 — the criterion's `python -c` printed `True True`, and a probe found the `journal_grammar_py` block of `runlog_lib.py` byte-identical to `journal.py`'s:
  run with tools/runlog and tools/runtime on PYTHONPATH; the probe extracted each block by its marker,
  268 lines, and found the redaction_py blocks equal too, 153 lines (PINNED 2026-12-05). The parity row's own run, and its
  red on one byte changed, are the close's.
- AC5 — `check_table_parity`, lifted from `tools/runtime/selftest.py` by `ast` into a probe, returned `[]`
  over the two `redaction.tsv` copies and over a CRLF copy, and `['line 24 (auth-header)']` over a copy
  with the `auth-header` row edited; `redaction.scan_secrets('Authorization: Bearer abcdefghijklmnop')`
  returned `[(22, 38, 'auth-header')]`.
- AC6 — `bash resume-tick.sh --repo <scratch>` exited 0 with the old line of `runtime.log` gone, and with `--dry-run` the line stayed and `journal — would prune` was printed:
  the scratch repository held a `.unattended.conf` and a line 400 days old, and the real tick printed
  `journal — pruned · runtime.log · 1 of 2 line(s)`. A copy of the tick in a directory holding no
  runtime kit printed its decision lines unchanged on stdout and `journal — not pruned` on stderr, exit 0.
