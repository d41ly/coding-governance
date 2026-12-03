# aHoistedArms close observations — the owed arms and the main loop's runs

**Serves:** journal TOOL-aHoistedArms-1 TOOL-aHoistedArms-3
**Caused-by:** TOOL-aHoistedArms-1

Made by the main loop on node a on 2026-11-17, after the last unit was terminal, per `doc.build-method#m8-closing-the-build`'s
"Observe the owed arms before the bar". No merge bar ran for any line below.

**Evidences:** TOOL-aHoistedArms-1
- AC1 — `bash tools/unattended/check-driver-populations.sh` at the tracked tree, `a36f7e939`, exited 0
  in 2.3 s and printed `driver-populations: parity 34 verb(s) rowed · matrix 17 free-text verb(s) driven · init block 52 key(s) defaulted`.
- AC2 — `sed -i '/^beat | /d'` on a scratch copy's suite, then `bash "$C"`: exit 1, the parity line naming
  `--beat`, `PARITY_ROWS` and the copy's `unattended.test.sh`.
- AC3 — `sed -i '/^_rf_matrix=/s/ wake / /'` on a scratch copy's suite, then `bash "$C"`: exit 1, the
  matrix line naming `--wake` and `_rf_matrix`.
- AC4 — `sed -i 's/KEEPALIVE_INTERVAL=""; //'` on a scratch copy's driver, then `bash "$C"`: exit 1,
  the init block line naming `KEEPALIVE_INTERVAL`.
- AC6 — the three inputs from `git show 78cc7c112:<path>` beside the tip's checker: exit 1, the parity
  line naming `--check-specs` and the matrix line naming `--record-round`.
- AC5 — the New arm `check-driver-populations.test.sh`, run on a scratch copy of the checker, its suite
  and the three inputs: RED with the parity miss's `status=1` replaced by `:` in the copy's checker,
  exit 1 on `FAIL AC2 a dropped parity row exits 1 -- got '0' want '1'`; GREEN on an unedited copy,
  exit 0, `PASS (22 assertions)`. AC6's arm printed SKIP in both, the copy holding no object database;
  its case is observed directly on the AC6 line above.

**Evidences:** TOOL-aHoistedArms-3
- AC4 — `bash tools/unattended/unattended.test.sh --shard 2/8` on a frozen clone at `e9a69d940`
  printed `PASS (644 assertions)` and no FAIL line, so no line names `--record-round` or `--wake` and
  S5's `hit` passed.
