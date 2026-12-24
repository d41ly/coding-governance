# TOOL-dSummedRow-2 — acceptance ledger

**Serves:** journal TOOL-dSummedRow-2
**Caused-by:** TOOL-dSummedRow-2

No merge bar, no self-test suite and no gate leg ran in this pass; the one gate it ran is the naming
lexicon (`lexicon.py --suggest`, OK for `check_rule_table`, `read_reconcile_class`,
`check_reconcile_rules` and `read_merge_attrs` as `py.function` and for `write_staged_driver` and
`write_ledger_home` as `sh.function`). The pass started from base `2c5dc7d725`. Every probe ran on
2026-12-22 from the repository root in Git Bash with `python -B`, `mr` loaded by path through
`importlib.util.spec_from_file_location`; the fixture repositories sat under `%TEMP%/dsr2fx`, each
built as group 53's `mkcheckrepo` builds one, with `memory/project/*.txt merge=rows` routing the home,
and each `fx.cmd_check([])` was read with stdout and stderr captured. `merge-rows.py --check` over the
real tree was not run: the role hook refuses it as the `row-driver view refusal` leg. Three deviation
records join this pass: `-deviation-3` (the `attrs` keyword), `-deviation-4` (the suite helpers) and
`-deviation-5` (the shell-role row the arms outgrow). OWED at the close, the main loop's: each
`New arm:` of §7 seen red on its staged break and green restored by a direct `--check`, the
`row-driver view refusal` leg over the real tree, the portability leg's shell-role row for
`merge-rows.test.sh`, and the `merge-rows.test.sh` suite's run, which waits on the owner's typed opt-in.

**Evidences:** TOOL-dSummedRow-2
- AC1 — `check_rule_table` — over `RECONCILE_RULES` and `DIRECTIONS` it returned `[]`; with `ceiling` deleted from a copy `['direction ceiling has no reconcile rule']`; with `widening` added `['rule for widening names no direction legacy_ledger declares']` (PINNED 2026-12-22).
- AC2 — `read_reconcile_class` — the `shrink-only` header returned `('ledger', 'sum')`; `direction widening` raised `ValueError` naming `memory/project/zprobe.txt` and `widening`; `# ledger · zprobe · direction shrink-only` raised `ValueError` naming the path and that the header does not parse; `tools/x/instructions.toml` returned `('manifest', '')` and a bullet file `('generic', '')` (PINNED 2026-12-22).
- AC3 — `check_reconcile_rules` — over this tree it returned no findings and a tally of 6 manifest, 47 ledger and 189 generic, summing to the 242 tracked paths `read_merge_attrs` answers `rows` for, 47 of which open `# ledger`; rules `conflict 2, lower 3, sum 42`, in 0.26 seconds (PINNED 2026-12-22).
- AC4 — `check FAILED` — in the fixture, a home naming `direction widening` returned 1 with stderr naming `memory/project/zprobe.txt` and `widening`; an unparseable header returned 1 naming the path; the driver copy with no `ceiling` row returned 1 naming `direction ceiling has no reconcile rule`, and one with a `widening` row returned 1 naming `rule for widening` (PINNED 2026-12-22).
- AC5 — `merge=rows path(s) graded:` — a valid `shrink-only` home returned 0 printing `3 merge=rows path(s) graded: 0 manifest, 1 ledger, 2 generic · ledger rules: conflict 0, lower 0, sum 1`; the fixture with no home returned 0 printing `0 ledger, 2 generic · ledger rules: conflict 0, lower 0, sum 0` (PINNED 2026-12-22).
- AC6 — `cmd_check.__doc__` — it names the reconcile-rule grade and states it does not check a path another driver merges or whether a rule is RIGHT for its population, and the module docstring's `--check` paragraph names the reconcile-rule grade (PINNED 2026-12-22).
- seen-red — `row-keyed merge driver replay` — red `83efb38c74` — green `80ec2c1565` — group 53 arm (g): in `%TEMP%/dsq` fixture repos built as `mkcheckrepo` builds one, the BASE driver has no rule table, so both staged breaks changed nothing (the arm's `cmp` guard reds) and `--check` exited 0; HEAD's exited 1 naming `direction ceiling has no reconcile rule` and `rule for widening names no direction` (PINNED 2026-12-22).
- seen-red — `row-keyed merge driver replay` — red `83efb38c74` — green `80ec2c1565` — group 53 arm (h): a `memory/project/zprobe.txt` home naming `widening`, then one whose header does not parse, exited 0 under the BASE driver's `--check`; HEAD's exited 1 naming the path each time (PINNED 2026-12-22).
- seen-red — `row-keyed merge driver replay` — red `83efb38c74` — green `80ec2c1565` — group 53 arm (i): the BASE driver's `--check` printed no `graded` line for the valid shrink-only home or the plain tree; HEAD's printed `0 manifest, 1 ledger, 2 generic` with `sum 1`, and `0 ledger` with every rule word at 0 (PINNED 2026-12-22).
