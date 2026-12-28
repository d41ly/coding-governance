# TOOL-dIndexedDesign-48 — acceptance ledger

**Serves:** log TOOL-dIndexedDesign-48
**Caused-by:** TOOL-dIndexedDesign-48

Every observation is the builder's, on 2026-12-27, node d, at base `afe235f29f`. The readings of AC1 and AC2 ran in one scratch
clone under `%TEMP%`, checked out at `13ad8a5c35`, the pass commit of TOOL-dIndexedDesign-16, with that commit's own
`check-arms.py`; no suite, no slice of one and no gate leg ran. S1 and S2 landed in that commit, as the spec's Rollout says,
so this pass writes S3's note alone.

**Evidences:** TOOL-dIndexedDesign-48
- AC1 — `python tools/memory-tree/check-arms.py --report` — at `13ad8a5c35` one row holds the site of `print_unready_refusal`:
  check 49, ARMED by `unattended.test.sh`, its signature `--dispatch refuses a build pass for a unit not ready to build`. No
  other row holds that run, and the report at this pass's base prints the row alike. With the shared prefix
  `--dispatch declares a build pass for a unit` staged back in the clone, the row printed that run and still read ARMED, the
  defect this unit cures.
- AC2 — `grep -c "refuses a build pass for a unit not ready to build"` — at `13ad8a5c35` the driver holds the run on its one site
  and the suite on the lines S2 of TOOL-dIndexedDesign-48 names alone, each also carrying `whose spec grades THIN`; this pass's
  base reads the same, and at `04fefcde5c` neither file held it. With those suite lines deleted in the clone, the site read
  unarmed, so no other line arms it.
- AC3 — `grep -n "TOOL-dIndexedDesign-48 S3"` — over the ledger of TOOL-dIndexedDesign-41 it prints the note, a continuation
  line under AC2's answer that names the literal run; this pass wrote it.

`tools/unattended/unattended.sh#check_unit_spec` and `print_unready_refusal`, cut from the driver and run with stubbed readers,
print the run followed by the THIN clause for a THIN state and refuse nothing for a READY one.

Owed to the close: the legs of the spec's Gates section, and the RED-first reading of the THIN arms on its `New arm:` line.
