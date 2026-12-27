# TOOL-dIndexedDesign-47 — acceptance ledger

**Serves:** log TOOL-dIndexedDesign-47
**Caused-by:** TOOL-dIndexedDesign-47

Every observation is the builder's, on 2026-12-27, node d, at base `834a003f4b`. The readings of AC1 ran in one scratch clone
under `%TEMP%`, checked out at `13ad8a5c35`, the pass commit of TOOL-dIndexedDesign-16, by this base's own `check-arms.py`,
which is the same bytes at both commits. No suite, no slice of one and no gate leg ran, and no tracked code changes here.

**Evidences:** TOOL-dIndexedDesign-47
- AC1 — `python tools/memory-tree/check-arms.py --report` — the row is check 49 of `tools/unattended/unattended.sh`, the site of
  `print_unready_refusal`, its signature `--dispatch refuses a build pass for a unit not ready to build`. With the THIN arms
  deleted by the criterion's `sed`, the row prints a blank flag, neither `ARMED` nor `PINNED`, and names no arming file. After
  `git checkout --` restores the suite, it reads `ARMED` by `tools/unattended/unattended.test.sh`, and the whole report is the
  same bytes as before the deletion. Between the readings only that row and its gate's armed count moved.
- AC2 — `grep -n "TOOL-dIndexedDesign-47 S2"` — over the ledger of TOOL-dIndexedDesign-41 it prints the note, a continuation
  line under AC2's answer that names `check-arms.py`; this pass wrote it.

At this pass's base the report prints the row `ARMED` alike, and the suite holds the run on the THIN arms alone.

Owed to the close: the legs of the spec's Gates section.
