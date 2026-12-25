# TOOL-aLeashedReaper-2 — acceptance ledger

**Serves:** log TOOL-aLeashedReaper-2
**Caused-by:** TOOL-aLeashedReaper-2

Every observation is the builder's, of 2026-12-23 on node a, by probes that import the module and call `run_scan`.

**Evidences:** TOOL-aLeashedReaper-2
- AC1 — `run_scan` — with the ledger's row for `tools/unattended/unattended.sh` one lower, the list of that file alone and the list
  with `tools/unattended/lib-unattended.sh` printed the same line: declares 41, measures 42. `sh_hygiene.py --spawn-idioms` over the
  row's own arguments printed 42 too. Over the real ledger both lists read `clean`.
- AC2 — `run_scan` — one more fork site in a touched file, taken from an untouched library, read `red` with one FINDING line and the
  widen remedy. The module before this unit said the site was gone and to delete the row.
- AC3 — `run_scan` — over a stub scanner, a finding naming the touched file late in the line was kept, and one holding it only inside a
  longer path was not.
- AC4 — `line <n>:` — a ledger row that does not parse gave `clean` and one NOTE that quotes it. With the NOTE cut nothing was printed.
- AC5 — `grep -c` — 0 for the deleted names, 0 and 0 for the old text, 1 and 1 for the new.

What this does not check: the arms in `run-gates.test.sh` as a suite, which starts only on the owner's typed opt-in, and a scanner that
exits 1 and prints no finding, which reads `clean` as it did before.
