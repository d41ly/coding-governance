# TOOL-dIndexedDesign-43 — acceptance ledger

**Serves:** log TOOL-dIndexedDesign-43
**Caused-by:** TOOL-dIndexedDesign-43

Every observation is the builder's, on 2026-12-27, node d, over this tree at base `41d783c7aa` with the pass's edit in
place. The scratch repositories stood under `%TEMP%` and are removed.

**Evidences:** TOOL-dIndexedDesign-43
- AC1 — `python -c` — `tree_lib.read_bindings` read the scratch `-inventory-1.md`, two `Of` and two `Verdict` lines, as
  `bound`, kind `inventory`; `build_records.read_record` gave no refusal and `Verdict` as a list of two in file order, the
  same where the lines stand apart from each other.
  The act of TOOL-dIndexedDesign-53 S2: S1 to S3 landed in unit 34's pass commit `dc66952ac3`, the first of this run whose
  `build_records.py` holds `repeatable`, so this criterion is read there and at HEAD.
  The act of TOOL-dIndexedDesign-53 S14: a field the kind declares repeatable is always a list and any other always a
  string; with one `Of` and one `Verdict` line each read as a list of one, and `Input` as a string.
- AC2 — `python -c` — the same record with a second `Input` line refused naming `Input` and "is given twice, at lines", and a
  deviation record with a second `Cause` line refused the same way. Over every kind of `KINDS`, each required field given
  twice is refused at the reader and at `check_field_keys`, save `Of` and `Verdict` of `inventory` and `Change` of `diff`;
  `check_field_keys` with no kind, the record door's call, refuses those three too.
- AC3 — `python build_records.py --fixture --plant typed-kinds` — exit 0, every typed kind `bound`, and the plant's
  `check_repeat_plant` compared both kinds' whole records, lists of two included, with what was written.

This pass's one product change is what section 5 of the spec states and the tree did not hold: a required repeatable field
whose every line is blank read as a list of empty strings and passed, and now reads as missing. The plant holds it.

`python build_records.py --fixture --plant typed-kinds` in a scratch copy of the kits passed unbroken, and exited 1 on each
of these: `repeatable` out of the `inventory` entry, the same out of `diff`, the blank rule out of `read_record`, a single
line read as a string, a repeat admitted for every field, and a list keeping its last line alone.

`python gen_build_index.py --inventory tFix` over `--plant inventory` still exited 0 with every built unit graded, and
`python build_records.py read` took that record with no refusal.

Owed to the close: the legs of the spec's Gates section, and the recorded RED-first reading of the arm it declares, the
`typed-kinds` plant of `tools/memory-tree/build_records.py`.
