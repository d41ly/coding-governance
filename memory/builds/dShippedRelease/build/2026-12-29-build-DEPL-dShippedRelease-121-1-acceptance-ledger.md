# DEPL-dShippedRelease-121 — acceptance ledger

**Serves:** log DEPL-dShippedRelease-121
**Caused-by:** DEPL-dShippedRelease-121

The builder pass of 2026-12-29, node d. It ran no merge bar, no self-test and no gate leg but the naming lexicon. Every
criterion was seen by the program's own cases with `GOVKIT_INSTALL_FROM=any-commit` assigned in the parent, and each failing
case in a scratch clone, by hand. The suite's own arm was called alone, by its function.

**Evidences:** DEPL-dShippedRelease-121
- AC1 — `python receipt_schema_5.py --fixture --case source-update` — on the tree it exits 0. Over a scratch clone whose `_cmd_update`
  calls `check_install_from` above its source-mode branch it exits 1, the case's own observation missed and the refusal
  printed whole, and the guard's holds. The case misses it too with the override left in, on the words the check prints.
- AC2 — `python receipt_schema_5.py --fixture --case env-grading` — it exits 0 and prints the name of every row of `CASES`, which holds
  each name the spec lists. Over a scratch clone without the one line that takes the override out of `CaseWorld`, it exits 1
  naming the first case, `step-bytes`, and each child with what it was handed. There each case of the spec's list misses
  the guard's observation, `source-update` too, whose own observation still holds: the green the spec is about.

The arm `check_case_env` plants the same line taken out, a child given no environment, one given a helper's, a live hook and a
case that starts nothing, and each is named for its own reason. The two worlds that should pass do. The variable and
`subprocess.Popen` are as they were after it, with the variable assigned in the parent and without.

`env-grading` runs every case whole, so by hand it takes minutes. The suite does not run it: it runs each case, whose last
observation is the same one. The arm itself takes under a second.
