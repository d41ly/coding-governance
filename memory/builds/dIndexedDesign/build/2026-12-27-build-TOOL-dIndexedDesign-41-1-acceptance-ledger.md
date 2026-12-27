# TOOL-dIndexedDesign-41 — acceptance ledger

**Serves:** log TOOL-dIndexedDesign-41
**Caused-by:** TOOL-dIndexedDesign-41

Every observation is the builder's, on 2026-12-27, node d, at base `84e8baac61`. The censuses ran in one scratch clone under
`%TEMP%`, checked out at each commit named, with that commit's own `check-arms.py` and conf; no suite, no slice of one and no
gate leg ran. S1 to S3 had landed in the passes the spec's Rollout names, so this pass changes no line of the driver.

**Evidences:** TOOL-dIndexedDesign-41
- AC1 — `python tools/memory-tree/check-arms.py --emit-floors` — at `13ad8a5c35`, `dc2c553075` and `a7454533e9`, the pass commits of
  units 16, 1 and 3, `tools/unattended/unattended.sh` reads at its token of `REFUSAL_CEILINGS`, and that token is the one the
  run's BASE `bafb40d45d` holds. In the form TOOL-dIndexedDesign-51 restates, every commit of `git log` over the driver from
  BASE to this pass's base reads the same, the pass commit of unit 38 among them.
  Note, TOOL-dIndexedDesign-51 S3: the three named passes give way to every commit of `git log --format=%H <base>..HEAD` over the driver.
- AC2 — `python tools/memory-tree/check-arms.py --report` — at `13ad8a5c35` the site of `print_unready_refusal` and the one of
  `check_run_markers` each read ARMED by `unattended.test.sh`. The first site's signature is the run
  `--dispatch refuses a build pass for a unit not ready to build`, the literal TOOL-dIndexedDesign-48 gives it. In the form
  TOOL-dIndexedDesign-51 and TOOL-dIndexedDesign-53 restate, one `fail 49 "` site staged inside `check_design_exit`, which
  held none, moved the census by one, and the reset clone read as before.
  Note, TOOL-dIndexedDesign-48 S3: `--dispatch refuses a build pass for a unit not ready to build` is the site's signature, and only the THIN arms carry it.
  Note, TOOL-dIndexedDesign-47 S2: for the composed THIN site, "read armed" gives way to a staged break `check-arms.py` reads both ways:
  unarmed with the THIN arms deleted, ARMED with them restored. The clause for the folded `fail 9` site stands.
  Note, TOOL-dIndexedDesign-51 S4: the plant reads "one literal `fail 49 "` site inside `check_design_exit`", which holds none.
  Note, TOOL-dIndexedDesign-53 S17: the fixture is a scratch clone, `check-arms.py --emit-floors` run with it as the working directory
  and that one site staged inside its `check_design_exit`.
- AC3 — `grep -n "TOOL-dIndexedDesign-41 S4"` — over the ledger of unit 38 it prints the note, a continuation line under AC5's
  answer that names `check-arms.py`; that unit's pass wrote it.

Two repairs of TOOL-dIndexedDesign-38 ride this pass, as this unit's deviation record says.
`tools/gate-lint/sh_hygiene.py#scan_file`, called in process over the hygiene suite, read the `DCP` loop as `loop-var-sub`
at base and as `loop-heredoc-plain` after the edit, and the variable `_dc_bt` holds the same one byte.
`tools/gate-lint/sh_hygiene.py#measure_code_lines`, called over every tracked shell file outside the memory root, matches
every row of `memory/project/shell-role.txt`; at base the driver's row alone differed.

Checked against the classes this pass can hit: a fixture that finds nothing, by the staged site that moved the census; a count
typed beside its source, by the in-process measure; and a presence probe, by reading each site's arm from the report.

Owed to the close: the legs of the spec's Gates section, the shell-hygiene and shell-line legs among them, and the hygiene
suite's decompose arms over the reworded variable.
